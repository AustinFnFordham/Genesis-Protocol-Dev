"""VF-04A R1: Rassira facial identity candidates WITH the sensory band (Gate A). Qwen-Image fp8 prompt-only
head-study sheets (front | left profile facing screen-left | three-quarter). Complexion and hairstyle are
offered as variants (owner's pick); identity locks are constant across the variants.
Usage: vf04a_r1_faces.py [variant ...] [--seeds 41001]"""
import argparse, sys
sys.path.insert(0, "E:/StarWars/visual-forge/scripts")
from genesis_vf import qwen_t2i_graph, run_job

OUT = "E:/StarWars/visual-forge/vf04a/r1-faces/candidates"
IDENTITY = (
    "Rassira, a young adult Miraluka woman of 21 with smooth youthful skin, a bounty hunter raised by Dathomiri "
    "witches. Distinctive, attractive face with mature poise: angular cheekbones, defined jaw, straight nose, full lips, elegant long neck. Expression of "
    "composed confidence, restrained amusement and a hint of judgment: a faint one-sided smirk, chin slightly raised. "
    "Bold black Dathomiri witch markings: sharp claw-like stripes sweeping across the cheeks, temples, jaw and down "
    "the neck. She has no eyes: as a Miraluka she was born without them. The whole eye region, from the eyebrows "
    "down to the top of the cheekbones and back to the temples, is covered by a wide seamless solid band of "
    "polished obsidian-black composite wrapping around the head at eye level, slim and close-fitting. "
    "The band is completely solid and opaque with no openings, no slits and no holes; its surface carries fine "
    "engraved angular ritual geometry, delicate dark-metal filigree edging, and one very thin restrained line of "
    "hunter-green light along its lower edge.")
VARIANTS = {
    "A": ("warm bronze-tan complexion", "extremely straight glossy black hair worn loose, falling past the chest, "
          "a clean center part"),
    "B": ("pale porcelain complexion with cool undertones", "extremely straight glossy black hair worn loose, "
          "falling past the chest, a clean center part"),
    "C": ("warm bronze-tan complexion", "sleek straight black hair pulled into a long high ponytail bound with "
          "dark-metal rings, a few straight strands framing the face"),
    "D": ("deep umber-brown complexion", "sleek asymmetric black hair: one side closely shaved with markings "
          "continuing over it, the other side long, straight and falling past the jaw to the chest"),
}
STYLE = ("Premium illustrated roleplaying-game character head-study sheet, the same woman three times side by side "
         "at the same scale and height: left, front view, face straight toward the viewer; middle, strict side "
         "profile with the nose pointing to the LEFT edge of the image; right, three-quarter view turned toward the "
         "left. Head, neck and bare shoulders only. Semi-realistic painted illustration: realistic proportions, "
         "painterly brushwork, soft rendered skin and form shading, selective fine ink contour lines, warm key "
         "light from the upper left, plain light warm-grey studio background, nothing else in frame.")
NEG = ("eyes, eyeballs, irises, pupils, eyelashes, eye holes, eye slits, domino mask, masquerade mask, superhero "
       "mask, eyes painted on the band, goggles, visor, cloth blindfold, flat cel shading, cartoon, "
       "bandage, sunglasses, glowing eyes, child, teenager, anime, photo, 3d render, text, letters, logo, "
       "watermark, signature, extra heads, four heads, two heads, magic effects, glowing runes, aura, crown, tiara, "
       "spikes, horns, middle-aged, wrinkles, old")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("variants", nargs="*", default=list(VARIANTS))
    ap.add_argument("--seeds", default="41001")
    a = ap.parse_args()
    for v in a.variants:
        comp, hair = VARIANTS[v]
        prompt = f"{STYLE} {IDENTITY} Complexion: {comp}. Hair: {hair}."
        for s in [int(x) for x in a.seeds.split(",")]:
            job = f"vf04a_r1_face_{v}_s{s}"
            run_job(qwen_t2i_graph(prompt, NEG, s, width=1584, height=1056, steps=28, cfg=3.0,
                                   filename_prefix=f"GenesisVF/{job}"), job, OUT, timeout=1200,
                    meta={"stage": "vf04a_R1_face_identity", "variant": v, "complexion": comp, "hair": hair,
                          "seed": s, "model": "qwen_image_fp8_e4m3fn.safetensors", "steps": 28, "cfg": 3.0,
                          "prompt": prompt, "negative": NEG})


if __name__ == "__main__":
    main()
