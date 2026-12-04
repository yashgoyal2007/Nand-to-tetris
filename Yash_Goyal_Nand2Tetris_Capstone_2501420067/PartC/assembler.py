#!/usr/bin/env python3
"""Two-pass Hack assembler for Yash Goyal, roll number 2501420067 (K=67).
K mod 3 = 1: report invalid source lines with their original line numbers.
"""
import sys
import os
import re

PREDEFINED = {
    'SP':0, 'LCL':1, 'ARG':2, 'THIS':3, 'THAT':4,
    'R0':0, 'R1':1, 'R2':2, 'R3':3, 'R4':4, 'R5':5, 'R6':6, 'R7':7,
    'R8':8, 'R9':9, 'R10':10, 'R11':11, 'R12':12, 'R13':13, 'R14':14, 'R15':15,
    'SCREEN':16384, 'KBD':24576
}
COMP = {
    '0':'0101010', '1':'0111111', '-1':'0111010', 'D':'0001100', 'A':'0110000', '!D':'0001101',
    '!A':'0110001', '-D':'0001111', '-A':'0110011', 'D+1':'0011111', 'A+1':'0110111',
    'D-1':'0001110', 'A-1':'0110010', 'D+A':'0000010', 'D-A':'0010011', 'A-D':'0000111',
    'D&A':'0000000', 'D|A':'0010101', 'M':'1110000', '!M':'1110001', '-M':'1110011',
    'M+1':'1110111', 'M-1':'1110010', 'D+M':'1000010', 'D-M':'1010011', 'M-D':'1000111',
    'D&M':'1000000', 'D|M':'1010101'
}
COMP['A+D'] = COMP['D+A']; COMP['M+D'] = COMP['D+M']
COMP['A&D'] = COMP['D&A']; COMP['M&D'] = COMP['D&M']
COMP['A|D'] = COMP['D|A']; COMP['M|D'] = COMP['D|M']
DEST = {'':'000', 'M':'001', 'D':'010', 'MD':'011', 'A':'100',
        'AM':'101', 'AD':'110', 'AMD':'111'}
JUMP = {'':'000', 'JGT':'001', 'JEQ':'010', 'JGE':'011',
        'JLT':'100', 'JNE':'101', 'JLE':'110', 'JMP':'111'}
VALID_SYMBOL = re.compile(r'^[A-Za-z_.$:][A-Za-z0-9_.$:]*$')

def assemble(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    cleaned_lines = []
    symbols = PREDEFINED.copy()

    # FIRST PASS: remove comments, ignore blank lines, record labels.
    for line_num, raw_line in enumerate(lines, 1):
        line = raw_line.split('//')[0].strip()
        if not line:
            continue
        if line.startswith('(') or line.endswith(')'):
            if not (line.startswith('(') and line.endswith(')')):
                raise ValueError(f"Line {line_num}: malformed label declaration")
            label = line[1:-1].strip()
            if not VALID_SYMBOL.match(label):
                raise ValueError(f"Line {line_num}: invalid label '{label}'")
            if label in symbols:
                raise ValueError(f"Line {line_num}: duplicate or reserved label '{label}'")
            symbols[label] = len(cleaned_lines)
        else:
            cleaned_lines.append((line, line_num))

    # SECOND PASS: translate instructions and allocate variables.
    binary_output = []
    symbol_address = 16
    for line, line_num in cleaned_lines:
        if line.startswith('@'):
            value_str = line[1:].strip()
            if not value_str:
                raise ValueError(f"Line {line_num}: missing A-instruction value")
            if value_str.isdigit():
                address = int(value_str)
            else:
                if not VALID_SYMBOL.match(value_str):
                    raise ValueError(f"Line {line_num}: invalid symbol '{value_str}'")
                if value_str not in symbols:
                    if symbol_address > 16383:
                        raise ValueError(f"Line {line_num}: variable address space exhausted")
                    symbols[value_str] = symbol_address
                    symbol_address += 1
                address = symbols[value_str]
            if address < 0 or address > 32767:
                raise ValueError(f"Line {line_num}: address out of bounds (0..32767)")
            binary_output.append(format(address, '016b'))
        else:
            dest, remainder = '', line
            if '=' in remainder:
                if remainder.count('=') != 1:
                    raise ValueError(f"Line {line_num}: malformed destination")
                dest, remainder = remainder.split('=', 1)
            if ';' in remainder:
                if remainder.count(';') != 1:
                    raise ValueError(f"Line {line_num}: malformed jump")
                comp, jump = remainder.split(';', 1)
            else:
                comp, jump = remainder, ''
            dest, comp, jump = dest.strip(), comp.strip(), jump.strip()
            if dest not in DEST:
                raise ValueError(f"Line {line_num}: invalid destination '{dest}'")
            if comp not in COMP:
                raise ValueError(f"Line {line_num}: invalid comp '{comp}'")
            if jump not in JUMP:
                raise ValueError(f"Line {line_num}: invalid jump '{jump}'")
            binary_output.append('111' + COMP[comp] + DEST[dest] + JUMP[jump])

    out_filename = os.path.splitext(filename)[0] + '.hack'
    with open(out_filename, 'w', encoding='utf-8') as f:
        for word in binary_output:
            f.write(word + '\n')


    print(f"Successfully assembled {filename} -> {out_filename}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python assembler.py <file.asm>")
        sys.exit(1)
    try:
        assemble(sys.argv[1])
    except (OSError, ValueError) as error:
        print(f"Assembler error: {error}", file=sys.stderr)
        sys.exit(1)
