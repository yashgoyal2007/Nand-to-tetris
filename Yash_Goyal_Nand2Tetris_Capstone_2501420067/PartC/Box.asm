// Nand2Tetris-I Capstone — Make the Computer Draw a Box
// Student: Yash Goyal | Roll No: 2501420067 | K=67
// K mod 4 = 3 => width = 64 pixels (4 screen words)
// K mod 3 = 1 => assembler reports invalid source lines with line numbers
// Top-left: screen row 67, column 0. Height: 20 rows.
// Keyboard pressed: black (-1); released: white (0).

(LOOP)
@KBD
D=M
@BLACK
D;JNE
@0
D=A
@FILL
M=D
@DRAW
0;JMP

(BLACK)
@1
D=-A
@FILL
M=D

(DRAW)
@18528
D=A
@PTR
M=D
@20
D=A
@ROWS
M=D

(ROW_LOOP)
@FILL
D=M
@PTR
A=M
M=D
@PTR
M=M+1
A=M
M=D
@PTR
M=M+1
A=M
M=D
@PTR
M=M+1
A=M
M=D

// PTR is start+4. Add 28 to reach the next screen row (32 words total).
@28
D=A
@PTR
M=D+M
@ROWS
M=M-1
D=M
@ROW_LOOP
D;JGT
@LOOP
0;JMP
