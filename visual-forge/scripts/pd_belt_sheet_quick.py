import sys; from PIL import Image
sys.path.insert(0,'.'); import pd_belt as P
rows=[]
for ch in ['aero','varon','rassira','togruta','rhowarr']:
    row=Image.new('RGB',(3*420,520),(255,255,255))
    for i,v in enumerate(P.VIEWS):
        im,_=P.load_view(ch,v); out=Image.new('RGBA',(1024,1024),(236,234,230,255)); out=Image.alpha_composite(out,Image.fromarray(im,'RGBA'))
        for p in ['strap','buckle','clip_L','clip_R','holster_L']:
            out=Image.alpha_composite(out,Image.open(P.FIT/f'{ch}_{v}_{p}.png'))
        y=int(P.json.load(open(P.GEO/f'{ch}_belt_fit.json'))['beltLineY_GW1'])
        row.paste(out.convert('RGB').crop((302,y-130,722,y+130)).resize((420,260)),(i*420,0))
        row.paste(out.convert('RGB').crop((302,y-260,722,y+260)).resize((210,260)),(i*420,260))
    rows.append(row)
S=Image.new('RGB',(1260,520*5)); [S.paste(r,(0,520*k)) for k,r in enumerate(rows)]
S.save(sys.argv[1])
