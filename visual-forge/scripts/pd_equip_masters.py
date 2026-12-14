"""Equipment design masters (owner GO 2026-12-13, first shared set). Qwen-Image 2.1 Turbo text-to-image, S2 style.
One common design master per item (addendum section 9: 'retain a common design master'), three views where relevant."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pd_gen as G               # noqa: E402
import vfs02_benchmark as r1     # noqa: E402
import genesis_vf as gv          # noqa: E402
import json

OUT = Path("E:/StarWars/visual-forge/paperdoll/equipment/masters")
SHEET3 = ("Equipment design reference sheet on a plain flat light-grey background: the same single item shown three times "
          "side by side at the same scale, as worn by an invisible ghost mannequin (no body, no skin, no head, hollow "
          "inside): left front view, middle left side view facing left, right back view. No text, no labels, no people.")
ITEMS = {
    "tunic": SHEET3 + (" The item: an original Jedi-style wrap tunic for the Star Wars High Republic era: hip-length, long "
                       "fitted sleeves, crossed wrap front closing to the wearer's left, layered over a thin high-collared "
                       "undertunic, in warm oatmeal and sand linen-like cloth with subtle darker tabard panels, visible "
                       "seams, folds and garment tension, no belt, no sash, no armor."),
    "boots": SHEET3 + (" The item: a pair of practical knee-high travel boots, dark chocolate-brown worn leather with "
                       "reinforced toe caps, a single side strap at the ankle and one below the knee, low practical heel, "
                       "visible stitching. Only the boots."),
    "pauldron": ("Equipment design reference sheet on a plain flat light-grey background: one single rigid armored "
                 "shoulder plate (pauldron) for a LEFT shoulder, shown three times side by side at the same scale: left "
                 "view from the front, middle view from the outer side, right view from the back. Layered curved "
                 "gunmetal plates with a thin aged bronze trim, two small rivets, a dark leather under-strap, "
                 "High Republic era craftsmanship, believable metal shading. No body, no text."),
    "beltparts": ("Product sheet on a plain flat light-grey background, items laid out separately with wide gaps, all "
                  "matching one design: top row: one long straight horizontal section of a dark brown leather utility "
                  "belt strap, 5 cm wide, with fine edge stitching and no buckle; middle row left: one rectangular "
                  "matte gunmetal belt buckle with a bronze inset line, front view; middle row centre: two identical "
                  "small gunmetal belt clips, front view; middle row right: one empty brown leather blaster pistol "
                  "holster with a belt loop, side view, muzzle down. No weapons, no people, no text."),
}


def main(names):
    for name in names:
        for seed in (81001, 81002):
            job = f"pd_master_{name}_s{seed}"
            OUT.mkdir(parents=True, exist_ok=True)
            if (OUT / f"{job}_00.png").exists():
                continue
            pos = G.STYLE + " " + ITEMS[name]
            g = r1.qwen_graph(pos, seed, 1536, 960)
            meta = {"milestone": "Paper-doll equipment set 1 (owner GO 2026-12-13)", "item": name, "seed": seed,
                    "executed_positive": pos, "model_files": r1.MODELS["qwen21turbo"]["files"]}
            side = gv.run_job(g, job, OUT, meta, timeout=1800)
            (OUT / f"{job}.json").write_text(json.dumps(side, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:] or list(ITEMS))
