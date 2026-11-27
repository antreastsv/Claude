from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
src=Image.open('banner-source.png').convert('RGB')
W,H=2560,1440
s=H/src.height*1.0
im=src.resize((round(src.width*s),H),Image.LANCZOS)
x0=(im.width-W)//2
shift=int(sys.argv[1]) if len(sys.argv)>1 else 170
canvas=Image.new('RGB',(W,H))
canvas.paste(im.crop((x0,0,x0+W,H)),(0,-shift))
# fill bottom strip: stretch the last rows, blur, darken
strip=im.crop((x0,H-60,x0+W,H)).resize((W,shift+10)).filter(ImageFilter.GaussianBlur(18))
dark=Image.new('RGB',strip.size,(10,12,16))
strip=Image.blend(strip,dark,0.45)
canvas.paste(strip,(0,H-shift-10))
# soft blend seam
mask=Image.linear_gradient('L').resize((W,80))
canvas.paste(strip.crop((0,0,W,80)),(0,H-shift-10-40),mask.transpose(Image.FLIP_TOP_BOTTOM).point(lambda v:255-v))
# fade the bottom 420px into a dark floor so the extension seam disappears
fade=Image.new('RGB',(W,420),(13,15,19))
g=Image.linear_gradient('L').resize((W,420)).point(lambda v:int(v*0.92))
canvas.paste(fade,(0,H-420),g)
d=ImageDraw.Draw(canvas)
fr=ImageFont.truetype('dm-normal.ttf',int(sys.argv[2]) if len(sys.argv)>2 else 118)
fi=ImageFont.truetype('dm-italic.ttf',int(sys.argv[3]) if len(sys.argv)>3 else 40)
title='STRANGE LEDGER'
ty=int(sys.argv[4]) if len(sys.argv)>4 else 540
# letter spacing
sp=14
widths=[d.textlength(c,font=fr) for c in title]
tw=sum(widths)+sp*(len(title)-1)
x=(W-tw)/2
for c,w in zip(title,widths):
    d.text((x+3,ty+4),c,font=fr,fill=(0,0,0))
    d.text((x,ty),c,font=fr,fill=(242,232,213)); x+=w+sp
tag='History that sounds made up  ·  New stories every week'
tw=d.textlength(tag,font=fi)
d.text(((W-tw)/2,ty+fr.size+18),tag,font=fi,fill=(214,168,96))
canvas.save('banner_final.png')
# preview with safe areas
p=canvas.copy(); pd=ImageDraw.Draw(p)
pd.rectangle(((W-1546)//2,(H-423)//2,(W+1546)//2,(H+423)//2),outline=(0,255,0),width=5)
pd.rectangle((0,(H-423)//2,W,(H+423)//2),outline=(255,0,0),width=5)
p.resize((1280,720)).save('banner_preview.png')
