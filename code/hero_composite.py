from PIL import Image, ImageDraw, ImageFont
import glob
src=sorted(glob.glob("hero_source/*.webp"))[0]
im=Image.open(src).convert("RGB"); W,H=im.size
# gradient scrim top
scrim=Image.new("RGBA",(W,int(H*0.46)),(20,20,20,0))
for y in range(scrim.height):
    a=int(235*(1-y/scrim.height)+60*(y/scrim.height))
    ImageDraw.Draw(scrim).line([(0,y),(W,y)],fill=(18,18,18,a))
im=Image.alpha_composite(im.convert("RGBA"),Image.alpha_composite(Image.new("RGBA",im.size,(0,0,0,0)),scrim)) if False else im
base=im.convert("RGBA"); base.alpha_composite(scrim,(0,0)); d=ImageDraw.Draw(base)
def font(sz,bold=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        try: return ImageFont.truetype(p,sz)
        except: pass
    return ImageFont.load_default()
d.text((60,45),"675",font=font(150),fill=(232,163,61,255))
d.text((62,215),"foreclosure starts in Denver, Jan-Nov 2026 -",font=font(44),fill=(242,234,216,255))
d.text((62,272),"already within 2 of all of 2025, with December still to count",font=font(44),fill=(242,234,216,255))
d.text((62,345),"Denver Public Trustee, Monthly Activity Report, November 2026; tract geography: Denver Open Data",font=font(26,False),fill=(200,200,200,255))
base.convert("RGB").save("hero.png")
open("hero-headline.txt","w").write("675 foreclosure starts, Jan-Nov 2026\n")
print("hero", base.size)
