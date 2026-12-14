import sys, glob; from PIL import Image
item=sys.argv[1]; out=sys.argv[2]
fs=sorted(glob.glob(f'E:/StarWars/visual-forge/paperdoll/equipment_fitted/pd_equipment_fitted_{item}_*_00.png'))
W=768; c=Image.new('RGB',(W*2,480*len(fs)//1),(255,255,255))
for k,f in enumerate(fs):
    tag=f.split('fitted_')[-1].replace('_00.png','')
    a=Image.open(f).convert('RGB').resize((W,480)); c.paste(a,(0,480*k))
    try:
        l=Image.open(f'E:/StarWars/visual-forge/paperdoll/equipment/layers/{tag}_panel.png'); bg=Image.new('RGB',l.size,(255,0,255)); bg.paste(l,(0,0),l); c.paste(bg.resize((W,480)),(W,480*k))
    except Exception as e: pass
c.save(out)
