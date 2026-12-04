# Nand2Tetris-I Capstone: Make the Computer Draw a Box

**Student:** Yash Goyal  
**Roll No:** 2501420067  
**K:** 67

## Personalized assignment values

| Parameter | Value |
|---|---:|
| K | 67 |
| K mod 3 | 1 |
| Required assembler feature | Invalid-line errors with source line numbers |
| K mod 4 | 3 |
| Starting screen row / column | 67 / 0 |
| Box height | 20 rows |
| Box width | 64 pixels (4 screen words) |
| First screen word address | 18528 |

The Hack screen starts at address 16384 and contains 32 words per row. The starting address is `16384 + (67 × 32) = 18528`. A 64-pixel row requires four 16-bit screen words.

## Project structure

- `PartA/` — CPU, Memory and Computer HDL files, supporting chips and static checks.
- `PartB/` — Python two-pass assembler, Add/Max/Rect/Pong sample programs and invalid-line tests.
- `PartC/` — personalized Box assembly program, generated machine code and tests.
- `Evidence/` — original screenshots retained unchanged from the supplied base project.

## Run local checks

```bash
python PartB/Tests/test_assembler.py
python PartC/Tests/test_box_output.py
python PartA/Tests/check_hdl_sources.py
```

## Run the assembler

```bash
python PartB/assembler.py PartB/Add.asm
python PartB/assembler.py PartB/Max.asm
python PartB/assembler.py PartB/Rect.asm
python PartB/assembler.py PartB/Pong.asm
python PartC/assembler.py PartC/Box.asm
```

`Pong.asm` is the compact Pong-style sample present in the supplied base project, not the full official game distribution.

## Evidence note

The screenshots in `Evidence/` are retained byte-for-byte from the original supplied project. They are reference screenshots from the base project and are not represented as newly captured Yash-specific test runs. Run the relevant simulators with this project to produce Yash's own execution evidence.
