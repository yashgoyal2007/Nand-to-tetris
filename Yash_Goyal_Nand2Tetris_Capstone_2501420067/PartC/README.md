# Part C — Keyboard-Controlled Box

Student: Yash Goyal | Roll No: 2501420067 | K=67

- Starting row: 67
- Height: 20 rows
- Width: 64 pixels = 4 screen words per row
- Starting screen address: 16384 + (67 × 32) = 18528
- K mod 4 = 3

The program checks KBD at address 24576. A pressed key causes black pixels (-1) to be written to four consecutive screen words in each target row. A released key causes white pixels (0) to be written. The program repeats the check continuously.

Run:
```bash
python assembler.py Box.asm
python Tests/test_box_output.py
```
