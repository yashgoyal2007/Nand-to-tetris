# Part B — Two-Pass Hack Assembler

Student: Yash Goyal | Roll No: 2501420067 | K=67

The assembler uses two passes. Pass 1 removes comments and blank lines and records label addresses. Pass 2 translates A-instructions and C-instructions into 16-bit binary words. Variables are assigned RAM addresses starting at 16.

**K mod 3 = 1:** invalid source lines are rejected with their original source line numbers. Diagnostics are printed to standard error, and the assembler exits with a non-zero status.

Run:
```bash
python assembler.py Add.asm
python assembler.py Max.asm
python assembler.py Rect.asm
python assembler.py Pong.asm
python Tests/test_assembler.py
```
