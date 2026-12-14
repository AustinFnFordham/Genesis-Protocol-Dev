"""Contact sheet: python sheet.py out.png label=path [label=path ...] [--cols N] [--h H]"""
import sys
from PIL import Image, ImageDraw
args=[a for a in sys.argv[2:] if not a.startswith('--')]
cols=int(next((a.split('=')[1] for a in sys.argv if a.startswith('--cols=')),len(args)))
H=int(next((a.split('=')[1] for a in sys.argv if a.startswith('--h=')),640))
bg=next((a.split('=')[1] for a in sys.argv if a.startswith('--bg=')),'white')
tiles=[]
for a in args:
    lab,p=a.split('=',1)
    im=Image.open(p).convert('RGBA')
    w=int(im.width*H/im.height); im=im.resize((w,H),Image.LANCZOS)
    if bg=='checker':
        c=Image.new('RGBA',im.size,(255,255,255,255)); d=ImageDraw.Draw(c)
        for y in range(0,H,16):
            for x in range(0,w,16):
                if (x//16+y//16)%2: d.rectangle([x,y,x+15,y+15],fill=(200,200,205,255))
    else: c=Image.new('RGBA',im.size,bg)
    c.alpha_composite(im); tiles.append((lab,c))
rows=(len(tiles)+cols-1)//cols; tw=max(t.width for _,t in tiles)
S=Image.new('RGB',(tw*cols,(H+28)*rows),(235,235,238)); d=ImageDraw.Draw(S)
for i,(lab,t) in enumerate(tiles):
    x=(i%cols)*tw; y=(i//cols)*(H+28)
    S.paste(t.convert('RGB'),(x+(tw-t.width)//2,y+28)); d.text((x+6,y+8),lab,fill=(20,20,20))
S.save(sys.argv[1]); print(sys.argv[1],S.size)
