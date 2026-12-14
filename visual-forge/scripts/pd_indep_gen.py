"""Independent-gear test, step 1 (owner: "Run that test", 2026-12-13 23:09Z): gear made independently of the five
characters, on a neutral mannequin, then fitted by code to all five (pd_indep_fit.py).

  1. Mannequin: Qwen-Image 2.1 Turbo turns the approved Aero base turnaround into a featureless matte grey artist's
     mannequin (same pose/outline, so the rig and GW1 registration carry over). It has no identity: no face, hair,
     skin, markings or underwear.
  2. Each original equipment piece is put on the mannequin ALONE (front / left profile / back), and cut by code later
     (mannequin vs mannequin-wearing-the-piece).
  3. One control: the jacket asked for as a standalone garment with no person (to record whether the model complies).
Outputs: paperdoll/indep/pd_indep_*.png (+ json sidecars). Bases are never modified."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import pd_gen as G  # noqa

R = Path("E:/StarWars/visual-forge/paperdoll")
BASE = R / "bases" / "pd_bases_aero_s77003_00.png"
MSEED, SEED = 87000, 87001

PIECES = {
    "chestplate": "a sculpted gunmetal-grey armoured chest plate with a raised central ridge, a matching back plate, and short "
                  "rounded shoulder guards, held by dark straps; it covers chest, upper back and the tops of the shoulders only",
    "jacket": "a hip-length olive-green padded flight jacket with long sleeves, a high stand-up collar, a front zip and two "
              "chest pockets, fitted at the waist and cuffs",
    "gloves": "a pair of tan leather gloves with dark padded knuckle plates, reaching halfway up the forearms",
    "helmet": "an open-face sand-coloured protective helmet that covers the top, back and sides of the head and the ears, "
              "with a short dark visor brim above the brow; the face stays uncovered",
}

MANNEQUIN = ("Edit image 1, which shows one figure in three panels (front, left profile, back). Turn the figure into a "
             "featureless artist's mannequin made of smooth matte light-grey material: keep exactly the same pose, body "
             "outline, proportions, size and position in every panel. Remove all identity: no face features (smooth "
             "head with only a faint nose and brow shape), no hair, no ears detail, no skin colour, no nipples, no "
             "markings, no underwear (the whole body is the same uniform grey). Keep the panel layout, framing and plain "
             "light background exactly.")

ON = ("Edit image 1, which shows a featureless grey mannequin in three panels (front, left profile, back). Put ONLY {d} "
      "on the mannequin in all three panels, the same design seen from each side, complete and well fitted. Nothing "
      "else: no other clothing, no belt, no hair, no accessories, no weapons, no text. Keep the mannequin, its pose, "
      "panel layout, framing and the plain light background exactly as in image 1.")

NOPERSON = ("A product turnaround of {d}, shown alone on a plain light background in three views side by side (front, left "
            "side, back). The garment only: no person, no mannequin, no body, no head, no hands. Clean concept-art "
            "rendering.")

if __name__ == "__main__":
    m = G.run("indep", "mannequin", MANNEQUIN, [BASE], MSEED, resolution=0, extra={"role": "neutral mannequin", "from_base": str(BASE)})
    print("mannequin", m, flush=True)
    for k, d in PIECES.items():
        p = G.run("indep", f"on_mannequin_{k}", ON.format(d=d), [m], SEED, resolution=0, extra={"piece": k, "description": d})
        print(k, p, flush=True)
    p = G.run("indep", "noperson_jacket", NOPERSON.format(d=PIECES["jacket"]), [], SEED, w=1536, h=960, extra={"control": "no-person request"})
    print("noperson", p, flush=True)
