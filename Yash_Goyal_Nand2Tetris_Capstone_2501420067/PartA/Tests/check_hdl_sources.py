from pathlib import Path
base=Path(__file__).resolve().parents[1]
cpu=(base/"CPU.hdl").read_text()
assert "instruction[0], b=positive" in cpu, "JGT must use the simulator-verified instruction[0] signal"
assert "instruction[1], b=zr" in cpu, "JEQ must use jump bit 1"
assert "instruction[2], b=ng" in cpu, "JLT must use the simulator-verified instruction[2] signal"
pc=(base/"Dependencies"/"PC.hdl").read_text()
assert "Register(in=nextValue, load=true, out=regOut)" in pc
assert "out=prevOut, out=out" not in pc
print("PASS: CPU jump instruction bits use Hack encoding order")
print("PASS: PC register uses an internal state net and explicit output")
