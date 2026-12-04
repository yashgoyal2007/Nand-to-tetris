# Part A - Hardware implementation

Main chips:
- `CPU.hdl`
- `Memory.hdl`
- `Computer.hdl`

Supporting HDL chips used by the implementation are in `Dependencies/`.

## Tests

The following genuine online Hardware Simulator screenshots are included in `../Evidence/PartA/`:
- CPU.tst: passed
- Memory.tst: passed
- ComputerAdd.tst: passed

ComputerMax.tst and ComputerRect.tst have not been run/captured in the supplied evidence. The official test scripts are part of the Nand2Tetris software/online IDE. Load the corresponding HDL chip and run the relevant official script before claiming those tests passed.

The local `Tests/check_hdl_sources.py` performs static source checks only. It is not a replacement for the official Hardware Simulator.
