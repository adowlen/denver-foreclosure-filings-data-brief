import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, pandas as pd, json
plt.rcParams.update({"figure.facecolor":"#232323","axes.facecolor":"#232323","text.color":"#f2ead8","axes.labelcolor":"#f2ead8","xtick.color":"#f2ead8","ytick.color":"#f2ead8","axes.edgecolor":"#888888"})
AMBER="#e8a33d"; TEAL="#2a9d8f"
s=json.load(open("stats.json")); nb=pd.read_csv("data/neighborhood_2025.csv")
# Chart 1: two labeled panels, separate scopes
fig,axes=plt.subplots(1,2,figsize=(10,4.2))
ax=axes[0]; yrs=[2023,2024,2025]; vals=[s[f"citywide_tract_filings_{y}"] for y in yrs]
ax.bar([str(y) for y in yrs],vals,color=AMBER); ax.set_title("Tract layers: filings by year\n(178 census tracts, Denver Open Data)",fontsize=10)
for i,v in enumerate(vals): ax.text(i,v+15,str(v),ha="center",fontsize=11)
ax.set_ylim(0,760)
ax=axes[1]; labels=["Jan-Nov\n2025","Jan-Nov\n2026"]; vals2=[602,675]
ax.bar(labels,vals2,color=TEAL); ax.set_title("Public Trustee: new foreclosure starts\n(citywide, Trustee monthly report)",fontsize=10)
for i,v in enumerate(vals2): ax.text(i,v+15,str(v),ha="center",fontsize=11)
ax.set_ylim(0,760)
fig.suptitle("Two sources, two scopes - not one series",color="#f2ead8",fontsize=11)
plt.tight_layout(); plt.savefig("charts/chart_two_scopes_trend.png",dpi=150); plt.close()
# Chart 2: neighborhoods by count with rates printed
top=nb.sort_values("filings",ascending=False).head(8).iloc[::-1]; top["rate"]=top.filings/top.owner_occ*100
fig,ax=plt.subplots(figsize=(9,4.6)); ax.barh(top.NBHD_NAME,top.filings,color=AMBER)
for i,(f,r) in enumerate(zip(top.filings,top.rate)): ax.text(f+1.5,i,f"{int(f)} filings - {r:.2f}% of owner-occupied homes (derived)",va="center",fontsize=9)
ax.set_xlim(0,118); ax.set_title("Filings by neighborhood, 2025 (tract layers)\nRate = filings / owner-occupied units in the same tracts, derived",fontsize=10)
plt.tight_layout(); plt.savefig("charts/chart_neighborhoods_2025.png",dpi=150); plt.close()
print("charts done")
