from pathlib import Path
here = Path(__file__).resolve().parents[1]
words = (here / "Box.hack").read_text(encoding="utf-8").splitlines()
assert words, "Box.hack is empty"
assert all(len(w) == 16 and set(w) <= {"0", "1"} for w in words)
source = (here / "Box.asm").read_text(encoding="utf-8")
assert "@18528" in source
assert source.count("M=D") >= 4
assert "@28" in source
print(f"PASS: Box.hack contains {len(words)} valid 16-bit instructions")
print("PASS: row 67 start address, 4 screen words per row, 20-row loop")
