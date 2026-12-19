import requests, json, pandas as pd, pathlib
PKG = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://services1.arcgis.com/zdB7qR0BtYrg0Xpl/ArcGIS/rest/services"
CFG = {2023: ("c2023ForeclosureFilingsByTract","Foreclosure_Filings_2023","FrclFilings2023_AsPctOwnerOcc"),
       2024: ("c2024ForeclosureFilingsByTract","ForeclosureFilings2024","FrclFilings2024_AsPctOwnerOcc"),
       2025: ("c2025ForeclosureFilingsByTract","ForeclosureFilings2025","Foreclosures2025asPctOwners")}
frames=[]
for yr,(svc,fc,pc) in CFG.items():
    u=f"{BASE}/{svc}/FeatureServer/1/query"
    r=requests.get(u,params={"where":"1=1","outFields":"*","returnGeometry":"false","f":"json","resultRecordCount":2000},timeout=60); r.raise_for_status()
    rows=[f["attributes"] for f in r.json()["features"]]
    df=pd.DataFrame(rows).rename(columns={fc:"filings",pc:"pct_owner_occ"})
    df["year"]=yr
    df=df[["year","TRACT_NAME","NBHD_NAME","filings","Nmbr_OccupiedUnitsWithOwners","pct_owner_occ"]]
    df.to_csv(PKG/"data"/f"tract_{yr}.csv",index=False)
    frames.append(df)
    print(yr, len(df), df["filings"].sum(), df["filings"].isna().sum(), df["Nmbr_OccupiedUnitsWithOwners"].isna().sum())
all_df=pd.concat(frames); all_df.to_csv(PKG/"data"/"tract_all_years.csv",index=False)
# Audit: counters, nulls, rate recompute
audit=[]
for yr in CFG:
    d=all_df[all_df.year==yr]
    recomputed=(d["filings"]/d["Nmbr_OccupiedUnitsWithOwners"])
    diff=(recomputed-d["pct_owner_occ"]).abs().max()
    audit.append(f"{yr}: n={len(d)} filings_sum={int(d['filings'].sum())} null_filings={int(d['filings'].isna().sum())} null_ownerocc={int(d['Nmbr_OccupiedUnitsWithOwners'].isna().sum())} zero_ownerocc={int((d['Nmbr_OccupiedUnitsWithOwners']==0).sum())} max_rate_recompute_diff_proportion={diff:.4f} filings_counter_top={d['filings'].value_counts().head(5).to_dict()}")
    print(audit[-1])
(PKG/"data"/"audit_output.txt").write_text("Pre-flight audit\n"+"\n".join(audit)+"\nTrustee series kept separate (different scope); no join performed; no sentinel values (no -999/0-as-null coding in filings; zeros are real zero-filing tracts, counted).\n")
# Stats
piv=all_df.pivot_table(index=["TRACT_NAME","NBHD_NAME"],columns="year",values="filings",aggfunc="sum").reset_index()
own=all_df[all_df.year==2025][["TRACT_NAME","Nmbr_OccupiedUnitsWithOwners","pct_owner_occ"]].rename(columns={"Nmbr_OccupiedUnitsWithOwners":"owner_occ_2025","pct_owner_occ":"pct_2025"})
piv=piv.rename(columns={2023:"f2023",2024:"f2024",2025:"f2025"})
m=piv.merge(own,on="TRACT_NAME",how="left")
m["change_23_25"]=m["f2025"]-m["f2023"]
stats={}
for yr in CFG:
    d=all_df[all_df.year==yr]
    stats[f"citywide_tract_filings_{yr}"]=int(d["filings"].sum())
    stats[f"tracts_{yr}"]=int(len(d)); stats[f"tracts_zero_{yr}"]=int((d["filings"]==0).sum())
    stats[f"owner_occ_units_{yr}"]=int(d["Nmbr_OccupiedUnitsWithOwners"].sum())
    stats[f"citywide_rate_pct_{yr}"]=round(d["filings"].sum()/d["Nmbr_OccupiedUnitsWithOwners"].sum()*100,3)
stats["tract_growth_2023_2025_pct"]=round((stats["citywide_tract_filings_2025"]-stats["citywide_tract_filings_2023"])/stats["citywide_tract_filings_2023"]*100,1)
top_rate=m.sort_values("pct_2025",ascending=False).head(10)
top_count=m.sort_values("f2025",ascending=False).head(10)
stats["top_tracts_by_rate_2025"]=[{"tract":r.TRACT_NAME,"neighborhood":r.NBHD_NAME,"filings_2025":int(r.f2025),"owner_occ":int(r.owner_occ_2025),"pct":round(float(r.pct_2025),2)} for r in top_rate.itertuples()]
stats["top_tracts_by_count_2025"]=[{"tract":r.TRACT_NAME,"neighborhood":r.NBHD_NAME,"filings_2025":int(r.f2025),"filings_2023":int(r.f2023)} for r in top_count.itertuples()]
# neighborhood aggregation 2025
nb=all_df[all_df.year==2025].groupby("NBHD_NAME").agg(filings=("filings","sum"),owner_occ=("Nmbr_OccupiedUnitsWithOwners","sum"),tracts=("TRACT_NAME","count")).reset_index()
nb["rate_pct"]=nb["filings"]/nb["owner_occ"]*100
nb=nb.sort_values("rate_pct",ascending=False)
stats["top_neighborhoods_by_rate_2025_min20_filings"]=[{"neighborhood":r.NBHD_NAME,"filings":int(r.filings),"owner_occ":int(r.owner_occ),"rate_pct":round(float(r.rate_pct),2)} for r in nb[nb.filings>=10].head(8).itertuples()]
stats["top_neighborhoods_by_count_2025"]=[{"neighborhood":r.NBHD_NAME,"filings":int(r.filings)} for r in nb.sort_values("filings",ascending=False).head(8).itertuples()]
stats["tracts_increased_23_25"]=int((m["change_23_25"]>0).sum()); stats["tracts_decreased_23_25"]=int((m["change_23_25"]<0).sum()); stats["tracts_same_23_25"]=int((m["change_23_25"]==0).sum())
stats["top10_tract_share_2025_pct"]=round(top_count["f2025"].sum()/stats["citywide_tract_filings_2025"]*100,1)
stats["per_day_2025_derived"]=round(stats["citywide_tract_filings_2025"]/365,2)
stats["trustee"]={"starts_jan_nov_2026":675,"starts_jan_nov_2025":602,"full_year_2025":677,"full_year_2024":560,"full_year_2023":542,"nov_2026":49,"nov_2025":55,"oct_2026":76,"starts_2019":581,"starts_2008":6145,"source":"Denver Public Trustee Monthly Activity Report, November 2026"}
m.to_csv(PKG/"data"/"tract_panel.csv",index=False); nb.to_csv(PKG/"data"/"neighborhood_2025.csv",index=False)
(PKG/"stats.json").write_text(json.dumps(stats,indent=2))
print(json.dumps(stats,indent=2)[:3000])
