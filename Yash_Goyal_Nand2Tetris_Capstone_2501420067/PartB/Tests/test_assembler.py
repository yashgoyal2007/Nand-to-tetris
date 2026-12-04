"""Repeatable checks for Yash Goyal's K=67 assembler feature."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
ASM = ROOT / "assembler.py"

def assemble(source: Path):
    return subprocess.run([sys.executable, str(ASM), str(source)],
                           cwd=ROOT, capture_output=True, text=True)

def check_words(path: Path):
    words = path.read_text(encoding="utf-8").splitlines()
    assert words, f"No machine code generated for {path.name}"
    assert all(len(w) == 16 and set(w) <= {"0", "1"} for w in words), path.name
    return words

for name in ("Add", "Max", "Rect", "Pong"):
    source = ROOT / f"{name}.asm"
    result = assemble(source)
    assert result.returncode == 0, result.stderr
    words = check_words(source.with_suffix(".hack"))
    print(f"PASS: {name}.asm assembled ({len(words)} instructions)")

# K=67 => K mod 3 = 1: invalid source lines must be reported with line numbers.
invalid = ROOT / "TestInvalid.asm"
invalid.write_text("// line 1 comment\n@0\nD=Q\n", encoding="utf-8")
try:
    result = assemble(invalid)
    assert result.returncode != 0, "Invalid instruction was accepted"
    assert "line 3" in result.stderr.lower(), result.stderr
    assert "invalid comp" in result.stderr.lower(), result.stderr
    print("PASS: invalid instruction is rejected with original source line number")
finally:
    invalid.unlink(missing_ok=True)
    invalid.with_suffix(".hack").unlink(missing_ok=True)

# A valid program must not create the K=18 symbols.txt export.
(ROOT / "symbols.txt").unlink(missing_ok=True)
result = assemble(ROOT / "Add.asm")
assert result.returncode == 0, result.stderr
assert not (ROOT / "symbols.txt").exists(), "symbol export should not be enabled for K=67"
print("PASS: K=67 invalid-line diagnostic feature selected")
