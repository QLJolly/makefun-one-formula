import os

ENTRY = """SAME FACE:paste FACE+STYLE verbatim;edit only{}.Swap FACE=anyone.
FACE:Mara Venn,34,long-oval,high cheekbones;wide-set almond hazel eyes 1-width apart,low thick brows;straight nose,narrow bridge;thin-upper/full-lower lip;chin cleft;mole 1cm under left eye;olive,pores+freckles;centre-part black blunt jaw-bob,straight hairline.
STYLE/LIGHT:photo 85mm f/2.8;muted teal/amber/cream,Portra400 grain;soft key left45,warm 3800K,teal fill,rim right hair,low-contrast shadows;motivate key left(window/lamp).
TEMPLATE:[FACE]+[STYLE],{SCENE=rainy cafe},{POSE=seated,gaze lens},{WARDROBE=knit},{CAMERA=waist-up}.Neg:lookalike,beauty-filter,plastic skin,moved mole,changed hair,neon,flash,extra fingers.
SCENES(same mole/bob/left-key):1 rainy cafe,knit,cup.2 desert bus-stop,rust coat,bob-ends lift.3 night library,teal cardigan,lamp left.
CHECK pass/fail:mole-left+cleft?eye-spacing/brows?bob/hairline?key-left/rim-right?amber-teal muted+grain,no plastic/neon?5 fingers?Fail=reroll;seed+ref,face-weight high.
"""

def validate(text):
    # Gate: UTF-8 text, 1-1000 characters, not only whitespace.
    assert text.strip(), "entry is empty"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, gate is 1000"
    for marker in ("FACE:", "STYLE/LIGHT:", "TEMPLATE:", "SCENES", "CHECK"):
        assert marker in text, f"missing section {marker}"
    for slot in ("{SCENE=", "{POSE=", "{WARDROBE=", "{CAMERA="):
        assert slot in text, f"missing slot {slot}"
    return text

def main():
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
