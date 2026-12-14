"""Register one assembly, then derive every fitted plate from its boundaries."""
from math import hypot
from pathlib import Path
import json

from PIL import Image, ImageChops, ImageDraw

FITTED = Path(__file__).resolve().parents[1]
SIZE = (390, 184)
CX, CY = 195, 92
SEAM = 4
CORE_CLEARANCE = 4.5
CORE = [(169,29),(221,29),(253,61),(253,123),(221,155),(169,155),(137,123),(137,61)]
VARIANTS = {4: [92], 6: [62,122], 8: [46,92,138]}


def offset(poly, distance):
    """Corner-preserving offset for this registered orthogonal/faceted family."""
    lines = []
    for a, b in zip(poly, poly[1:] + poly[:1]):
        dx, dy = b[0] - a[0], b[1] - a[1]
        length = hypot(dx, dy)
        nx, ny = -dy / length, dx / length
        lines.append((nx, ny, nx * a[0] + ny * a[1] + distance))
    result = []
    for a, b in zip(lines[-1:] + lines[:-1], lines):
        cross = a[0] * b[1] - a[1] * b[0]
        result.append(((a[2] * b[1] - a[1] * b[2]) / cross, (a[0] * b[2] - a[2] * b[0]) / cross))
    return result


def cut_y(poly, level, above):
    def inside(point):
        return point[1] <= level if above else point[1] >= level

    out = []
    for a, b in zip(poly, poly[1:] + poly[:1]):
        if inside(a):
            out.append(a)
        if inside(a) != inside(b):
            t = (level - a[1]) / (b[1] - a[1])
            out.append((a[0] + t * (b[0] - a[0]), level))
    return out


def values(poly):
    return [[round(x, 4), round(y, 4)] for x,y in poly]


def bounds(poly):
    xs,ys=zip(*poly)
    return [min(xs),min(ys),max(xs)-min(xs),max(ys)-min(ys)]


def partition(count):
    expanded = offset(CORE, -CORE_CLEARANCE)
    x0,y0 = expanded[0]
    x3,y3 = expanded[5]
    left = [(8,12),(17,3),(193,3),(193,y0),(x0,y0),expanded[7],expanded[6],
            (x3,y3),(193,y3),(193,181),(17,181),(8,172)]
    splits = [3-SEAM/2,*VARIANTS[count],181+SEAM/2]
    result = []
    for row,(start,end) in enumerate(zip(splits,splits[1:]), 1):
        high, low = start + SEAM/2, end - SEAM/2
        contour = cut_y(cut_y(left,high,False),low,True)
        for side in ("left","right"):
            reverse = side == "right"
            position = (CX+124 if reverse else CX-124, (high+low)/2)
            poly = [(390-x,y) for x,y in contour[::-1]] if reverse else contour
            ox = 260 if reverse else 14
            entry = {
                "id":f"ui06.speak.{side}.{row}", "side":side, "row":row,
                "contour":values(poly), "bounds":bounds(poly),
                "touch":[ox,high,116,low-high],
                "glyph":[position[0],position[1]-10],
                "label":[position[0],position[1]+10],
                "protected":[ox+3,high+3,110,low-high-6],
            }
            result.append(entry)
    result.append({
        "id":"ui06.speak.core","side":"center","row":0,
        "contour":values(CORE),"bounds":bounds(CORE),
        "touch":[150,53,90,78],"glyph":[195,65],"label":[195,112],"protected":[146.5,53,97,78],
    })
    return result


def path(poly):
    return "M" + "L".join(f"{x:.3f},{y:.3f}" for x,y in poly) + "Z"


def svg(width,height,ink):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">{ink}</svg>\n'


def guide_mark(x,y,color):
    return f'<path d="M{x-4} {y}h8m-4-4v8" fill="none" stroke="{color}" stroke-width=".8"/>'


def rectangle(box,stroke,dash=""):
    x,y,w,h=box
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{stroke}" stroke-width=".85" stroke-dasharray="{dash}"/>'


def safe_mask(poly,scale=6):
    field=Image.new("L",(SIZE[0]*scale,SIZE[1]*scale))
    ImageDraw.Draw(field).polygon([(round(x*scale),round(y*scale)) for x,y in poly],fill=255)
    return field


def verify(parts):
    merged=Image.new("L",(SIZE[0]*6,SIZE[1]*6))
    for part in parts:
        layer=safe_mask(part["contour"])
        assert not ImageChops.multiply(layer,merged).getbbox(), part["id"]
        merged=ImageChops.lighter(merged,layer)
        inset=safe_mask(offset(part["contour"],1))
        x,y,w,h=part["protected"]
        assert inset.crop(tuple(round(v*6) for v in (x,y,x+w,y+h))).getextrema()==(255,255),part["id"]
    histogram=merged.histogram()
    return round(histogram[255]*100/(SIZE[0]*SIZE[1]*36),2)


def plate_diagram(parts,kind,count):
    exploded = kind == "exploded"
    width,height = (426,224) if exploded else SIZE
    common = f'<rect width="{width}" height="{height}" fill="#181818"/>'
    if kind not in ("assembled",):
        dx,dy=(18,20) if exploded else (0,0)
        common += f'<path d="M{CX+dx} 0V{height} M0 {CY+dy}H{width}" stroke="#777" stroke-width=".6" stroke-dasharray="4 4"/>'
    for part in parts:
        edge="#eeeeee" if kind != "assembled" else "none"
        color="#a9a9a9" if part["side"]!="center" else "#ddd"
        dx,dy=0,0
        if exploded:
            dx=18+{"left":-10,"center":0,"right":10}[part["side"]]
            rows=count//2
            dy=20+(part["row"]-(rows+1)/2)*7 if part["row"] else 20
        common += f'<g transform="translate({dx} {dy})"><path d="{path(part["contour"])}" fill="{color}" stroke="{edge}" stroke-width=".75"/>'
        if kind=="registration":
            common += rectangle(part["touch"],"#555","3 2")+rectangle(part["protected"],"#fff","2 2")
            common += guide_mark(*part["glyph"],"#222")+guide_mark(*part["label"],"#222")
        if exploded:
            x,y=part["label"]
            symbol="Core" if not part["row"] else part["side"][0].upper()+str(part["row"])
            common += f'<text x="{x}" y="{y}" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#222">{symbol}</text>'
        common += "</g>"
    return svg(width,height,common)


def write():
    target=FITTED/"studies"
    target.mkdir(parents=True,exist_ok=True)
    variants={}
    for count in VARIANTS:
        parts=partition(count)
        occupied=verify(parts)
        variants[str(count)]={"positions":parts,"coveragePercent":occupied,"minimumSideTargetAt320CssPx":
                               round(min(p["touch"][3] for p in parts if p["row"])*320/390,2)}
        for kind in ("assembled","seams","exploded","registration"):
            (target/f"{count}-{kind}.svg").write_text(plate_diagram(parts,kind,count),encoding="utf-8",newline="\n")
    record={"units":"CSS px at 390 px reference width","canvas":SIZE,"axes":[CX,CY],"seam":SEAM,
            "coreClearance":CORE_CLEARANCE,"selectedPositions":6,
            "safeBottomMinimum":23,"variants":variants}
    (FITTED/"geometry.json").write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8",newline="\n")
    for count,variant in variants.items():
        print(f"{count} positions · {variant['coveragePercent']}% occupied · {variant['minimumSideTargetAt320CssPx']} px shortest side target at 320 px")


if __name__=="__main__":
    write()
