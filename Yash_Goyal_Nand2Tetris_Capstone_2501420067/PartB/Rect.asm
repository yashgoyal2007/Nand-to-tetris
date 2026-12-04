// Draws a rectangle at the top-left of the screen.
// R0 contains the height in rows; each row is one 16-pixel word.
@R0
D=M
@n
M=D
@SCREEN
D=A
@addr
M=D
(LOOP)
@n
D=M
@END
D;JLE
@addr
A=M
M=-1
@addr
M=M+1
@n
M=M-1
@LOOP
0;JMP
(END)
@END
0;JMP
