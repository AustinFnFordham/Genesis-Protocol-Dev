"""Export the selected fitted instrument with the qualified UI-01 ceramic coupon."""
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json

from PIL import Image, ImageChops, PngImagePlugin

from geometry import FITTED, SIZE, offset, path, svg, safe_mask

PACKAGE = FITTED.parents[1]
UI01 = PACKAGE / "ui-01"
COUPON = UI01 / "proof/references/conditioned.png"
GEOMETRY = FITTED / "geometry.json"
ASSETS = FITTED / "assets"
DENSITIES = (2,3)
PLANES = ("shadow","housing","bevel","well","selection","material","trim","illumination","focus")
TOKENS = json.loads((PACKAGE / "ui-05.2/theme-tokens.json").read_text(encoding="utf-8"))
DEFAULT = {group:dict(zip(roles,TOKENS["palettes"]["default"][group])) for group,roles in TOKENS["roles"].items()}

source = spec_from_file_location("ui01_layers",UI01 / "forge/render_layers.py")
legacy = module_from_spec(source)
source.loader.exec_module(legacy)


def digest(file):
    return sha256(file.read_bytes()).hexdigest()


def write_text(file,source):
    file.parent.mkdir(parents=True,exist_ok=True)
    file.write_text(source,encoding="utf-8",newline="\n")


def token(group,name):
    return f"var(--theme-{group}-{name},{DEFAULT[group][name]})"


def gradient(name,stops,width=1,height=1):
    ink = "".join(f'<stop offset="{t}" stop-color="{color}"/>' for t,color in stops)
    return f'<linearGradient id="{name}" x2="{width}" y2="{height}" gradientUnits="objectBoundingBox">{ink}</linearGradient>'


def mark(poly, *, fill="none", stroke="none", weight=1, opacity=1):
    return f'<path d="{path(poly)}" fill="{fill}" stroke="{stroke}" stroke-width="{weight}" opacity="{opacity}" stroke-linejoin="round"/>'


def band(outer,inner,fill,opacity=1):
    return f'<path d="{path(outer)+path(inner)}" fill-rule="evenodd" fill="{fill}" opacity="{opacity}"/>'


def line(points,color,width,opacity=1):
    coords=" ".join(f"{x:.3f},{y:.3f}" for x,y in points)
    return f'<polyline points="{coords}" fill="none" stroke="{color}" stroke-width="{width}" opacity="{opacity}" stroke-linecap="round" stroke-linejoin="round"/>'


def fastener(x,y):
    return (
        f'<circle cx="{x}" cy="{y}" r="1.85" fill="#101417" stroke="{token("metallic","dark")}" stroke-width=".72"/>'
        +line([(x-.63,y+.32),(x+.63,y-.32)],token("metallic","mid"),.62,.65)
    )


def glancing_edges(outer,inner,light):
    """Expose the upper and left metal facets with one shared assembly light."""
    ink = []
    for i,(a,b) in enumerate(zip(outer,outer[1:]+outer[:1])):
        dx,dy=b[0]-a[0],b[1]-a[1]
        strength=max(0,(.8*dx-.36*dy)/(dx*dx+dy*dy)**.5)
        if strength>.12:
            other=(i+1)%len(inner)
            ink.append(mark([a,b,inner[other],inner[i]],fill=light,opacity=.25*strength))
    return "".join(ink)


def build(part,slug):
    contour=part["contour"]
    core=part["side"]=="center"
    wall, lip, collar = [offset(contour,n) for n in (1.15,2.6,4.3)]
    face, glass = [offset(contour,n) for n in ((7.7,10.4) if core else (6.7,8.1))]
    sid=lambda plane: f"fit-{slug}-{plane}"
    well_ref,body_ref,rim_ref,lip_ref=map(sid,("glass","body","rim","lip"))
    material=lambda role: token("material",role)
    trim=lambda role: token("metallic",role)
    neutral=lambda role: token("reading",role)

    shadow='<defs><filter id="'+sid("soft")+'" x="-8%" y="-12%" width="116%" height="130%"><feGaussianBlur stdDeviation=".85"/></filter></defs>'
    shadow+=f'<g transform="translate(0 1.7)" filter="url(#{sid("soft")})">'+mark(contour,fill="#02060a",opacity=.84)+"</g>"
    body="<defs>"+gradient(body_ref,[(0,material("hi")),(.13,material("mid")),(.52,material("base")),(1,material("deep"))],.31,1)+"</defs>"
    body+=mark(contour,fill=material("black"))
    body+=mark(wall,fill=f"url(#{body_ref})",stroke=material("deep"),weight=.45)

    rim="<defs>"+gradient(rim_ref,[(0,trim("hi")),(.19,trim("mid")),(.40,material("mid")),(.76,material("black")),(1,trim("dark"))],.24,1)
    rim+=gradient(lip_ref,[(0,material("hi")),(.52,material("mid")),(.87,material("deep")),(1,material("base"))],.22,1)+"</defs>"
    rim+=band(wall,lip,f"url(#{rim_ref})", .91 if core else .82)
    rim+=glancing_edges(wall,lip,trim("hi"))
    rim+=band(lip,collar,material("black"),.71)
    rim+=band(collar,face,f"url(#{lip_ref})",.79)
    rim+=mark(face,stroke=trim("dark"),weight=.78,opacity=.72)
    rim+=band(face,glass,material("black"),.85)

    well="<defs>"+gradient(well_ref,[(0,material("mid")),(.16,material("base")),(.52,neutral("field")),(.87,neutral("well")),(1,material("black"))],.19,1)+"</defs>"
    well+=mark(glass,fill=f"url(#{well_ref})")
    well+=mark(offset(contour,9 if not core else 11.3),stroke=material("hi"),weight=.55,opacity=.48)
    if core:
        well+=mark(offset(contour,13),stroke=trim("dark"),weight=.8,opacity=.75)

    accent=mark(offset(contour,3.4),stroke=trim("dark"),weight=.56,opacity=.71)
    accent+=mark(offset(contour,7.3 if not core else 9.4),stroke=trim("mid"),weight=.55,opacity=.62)
    if core:
        accent+=fastener(158,60)+fastener(232,60)+fastener(158,124)+fastener(232,124)
        glow=line([(179,35.4),(211,35.4)],token("illumination","primary"),1.35)
        glow+=line([(179,148.6),(211,148.6)],token("illumination","primary"),1.35)
    else:
        left=part["side"]=="left"
        x=21 if left else 369
        y=part["touch"][1]+part["touch"][3]-7
        direction=1 if left else -1
        accent+=line([(x,y),(x+direction*10,y)],trim("mid"),.7,.82)
        accent+=line([(x+direction*13,y),(x+direction*16,y)],trim("mid"),.7,.62)
        datum=28 if left else 362
        top=part["touch"][1]+5.15
        glow=line([(datum-10,top),(datum+10,top)],token("illumination","primary"),1.28)

    selected=mark(glass,fill=token("interaction","selection"),opacity=.73)
    selected+=mark(offset(contour,8.4 if not core else 11),stroke=token("illumination","primary"),weight=1.15,opacity=.94)
    focus=mark(offset(contour,1.8),stroke=token("interaction","focus"),weight=1.7)
    return {"shadow":shadow,"housing":body,"bevel":rim,"well":well,"trim":accent,"illumination":glow,
            "focus":focus,"selection":selected}


def material_tile():
    grain=legacy.material_detail(COUPON,(SIZE[0]*6,SIZE[1]*6))
    dark=grain.point(lambda n: min(53,max(0,round(2.9*(128-n)))))
    pearl=grain.point(lambda n: min(49,max(0,round(2.65*(n-128)))))
    return dark,pearl


def material(part,grain):
    contour=part["contour"]
    field=safe_mask(offset(contour,2.9))
    reading=safe_mask(offset(contour,8.1 if part["row"] else 10.4))
    # Qualified ceramic relief remains brighter on exposed shoulders than under native ink.
    protected=ImageChops.subtract(field,reading.point(lambda n: round(n*.49)))
    base=Image.new("RGBA",field.size,(6,8,10,0))
    base.putalpha(ImageChops.multiply(grain[0],protected))
    lighter=Image.new("RGBA",field.size,(210,210,208,0))
    lighter.putalpha(ImageChops.multiply(grain[1],protected))
    base.alpha_composite(lighter)
    return base


def wireframe(part):
    contour=part["contour"]
    x,y,w,h=part["bounds"]
    left=max(0,x-12)
    top=max(0,y-10)
    width=min(390-left,w+24)
    height=min(184-top,h+20)
    outline=mark(contour,fill="#4a4a4a",stroke="#dedede")
    from geometry import rectangle,guide_mark
    outline+=rectangle(part["touch"],"#bbb","3 2")+rectangle(part["protected"],"#eee","2 2")
    outline+=guide_mark(*part["glyph"],"#ddd")+guide_mark(*part["label"],"#ddd")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:.3f}" height="{height:.3f}" '
            f'viewBox="{left:.3f} {top:.3f} {width:.3f} {height:.3f}">'
            f'<rect x="{left}" y="{top}" width="{width}" height="{height}" fill="#212121"/>{outline}</svg>\n')


def manufacture_parts(parts, grain, count):
    packed=[]
    for part in parts:
        slug=part["id"].replace("ui06.speak.","").replace(".","-")
        directory=ASSETS/slug if count == 6 else ASSETS/str(count)/slug
        directory.mkdir(parents=True,exist_ok=True)
        drawings=build(part,slug if count == 6 else f"fit-{count}-{slug}")
        vectors={}
        for plane,ink in drawings.items():
            file=directory/f"{plane}.svg"
            write_text(file,svg(*SIZE,ink))
            vectors[plane]={"file":file.relative_to(FITTED).as_posix(),"sha256":digest(file)}
        texture=material(part,grain)
        rasters={}
        for dpr in DENSITIES:
            file=directory/f"material@{dpr}x.png"
            metadata=PngImagePlugin.PngInfo()
            metadata.add(b"sRGB",bytes([0]))
            texture.resize((SIZE[0]*dpr,SIZE[1]*dpr),Image.Resampling.LANCZOS).save(file,pnginfo=metadata,optimize=True)
            rasters[str(dpr)]={"file":file.relative_to(FITTED).as_posix(),"sha256":digest(file)}
        wire=directory/"wireframe.svg"
        write_text(wire,wireframe(part))
        identifier=part["id"] if count == 6 else f"ui06.command.fitted.{count}.{part['side']}.{part['row']}"
        packed.append({**part,"id":identifier,"slug":slug,"vectors":vectors,"material":rasters,
                       "wireframe":wire.relative_to(FITTED).as_posix(),"wireSha256":digest(wire),"inline":drawings})
    return packed


def write():
    geometry=json.loads(GEOMETRY.read_text(encoding="utf-8"))
    grain=material_tile()
    packed=manufacture_parts(geometry["variants"]["6"]["positions"],grain,6)
    variants={}
    for count in (4,8):
        shoulders=geometry["variants"][str(count)]["positions"][:-1]
        variants[str(count)]=manufacture_parts(shoulders,grain,count)+[packed[-1]]
    manifest={"family":"genesis.command.fitted","status":"review candidate","viewBox":[0,0,*SIZE],
              "assembly":"four, six or eight complementary controls sharing a fitted Core; uniform scale only",
              "geometrySha256":digest(GEOMETRY),"layerOrder":PLANES,
              "seamCssPxAt390":geometry["seam"],"coreClearanceCssPxAt390":geometry["coreClearance"],
              "minimumSafeBottomCssPx":geometry["safeBottomMinimum"],
              "manufacturing":{"vectorRecipe":"forge/manufacture.py","geometryRecipe":"forge/geometry.py",
                               "materialPrimitive":"../../ui-01/forge/render_layers.py#material_detail",
                               "conditioningRecord":"../../ui-01/proof/run-record.json",
                               "ceramicCoupon":"../../ui-01/proof/references/conditioned.png",
                               "ceramicCouponSha256":digest(COUPON),"conditioning":"Retained qualified ComfyUI coupon. No new generation pass.",
                               "rasterDensities":DENSITIES,"export":"sRGB straight alpha"},
              "parts":[{k:v for k,v in p.items() if k!="inline"} for p in packed],
              "alternateShoulders":{n:[{k:v for k,v in p.items() if k!="inline"} for p in variant[:-1]]
                                    for n,variant in variants.items()}}
    write_text(FITTED/"asset-manifest.json",json.dumps(manifest,indent=2)+"\n")
    runtime={"viewBox":[0,0,*SIZE],"layerOrder":PLANES,"parts":packed,"variants":variants}
    write_text(FITTED/"asset-data.js","// Generated by fitted/forge/manufacture.py\nwindow.GenesisFittedAssets = "+json.dumps(runtime,separators=(",",":"))+";\n")
    total=len(packed)+sum(len(v)-1 for v in variants.values())
    print(f"{total} fitted parts, {total*8} independent SVG planes, {total*2} ceramic densities.")


if __name__=="__main__":
    write()
