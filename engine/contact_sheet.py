"""python3 engine/contact_sheet.py <stills_dir> <out_prefix> [cols] [rows]: tile stills into labelled contact sheets."""
import sys, glob, os
from PIL import Image, ImageDraw, ImageFont
fs=sorted(glob.glob(sys.argv[1]+"/t*.jpeg")); C=int(sys.argv[3]) if len(sys.argv)>3 else 3; R=int(sys.argv[4]) if len(sys.argv)>4 else 4
for k in range(0,len(fs),C*R):
    s=Image.new("RGB",(C*640,-(-min(C*R,len(fs)-k)//C)*360))
    for i,f in enumerate(fs[k:k+C*R]):
        im=Image.open(f).resize((640,360)); d=ImageDraw.Draw(im); d.rectangle([0,0,78,22],fill=(0,0,0)); d.text((5,4),os.path.basename(f)[1:-5],fill=(255,255,0),font=ImageFont.load_default(15)); s.paste(im,((i%C)*640,(i//C)*360))
    s.save(f"{sys.argv[2]}{k//(C*R)}.jpg",quality=82)
print(len(fs))
