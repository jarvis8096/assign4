import ply.lex as lex
import ply.yacc as yacc
import math

# ---------------- LEX ---------------- #

tokens = (
    'NUMBER', 'PLUS', 'MINUS', 'TIMES', 'DIVIDE',
    'LPAREN', 'RPAREN', 'NAME', 'EQUALS'
)

t_PLUS    = r'\+'
t_MINUS   = r'-'
t_TIMES   = r'\*'
t_DIVIDE  = r'/'
t_LPAREN  = r'\('
t_RPAREN  = r'\)'
t_EQUALS  = r'='

t_ignore = " \t"

def t_NUMBER(t):
    r'\d+(\.\d+)?'
    t.value = float(t.value)
    return t

def t_NAME(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    return t

def t_error(t):
    print("Illegal character:", t.value[0])
    t.lexer.skip(1)

lexer = lex.lex()

# ---------------- YACC ---------------- #

# Symbol table for variables
names = {}

# Precedence rules
precedence = (
    ('left', 'PLUS', 'MINUS'),
    ('left', 'TIMES', 'DIVIDE'),
)

# Assignment
def p_statement_assign(p):
    'statement : NAME EQUALS expression'
    names[p[1]] = p[3]
    print(f"{p[1]} = {p[3]}")

# Expression
def p_statement_expr(p):
    'statement : expression'
    print("Result =", p[1])

# Arithmetic operations
def p_expression_binop(p):
    '''expression : expression PLUS expression
                  | expression MINUS expression
                  | expression TIMES expression
                  | expression DIVIDE expression'''
    if p[2] == '+': p[0] = p[1] + p[3]
    elif p[2] == '-': p[0] = p[1] - p[3]
    elif p[2] == '*': p[0] = p[1] * p[3]
    elif p[2] == '/': p[0] = p[1] / p[3]

# Grouping
def p_expression_group(p):
    'expression : LPAREN expression RPAREN'
    p[0] = p[2]

# Numbers
def p_expression_number(p):
    'expression : NUMBER'
    p[0] = p[1]

# Variables
def p_expression_name(p):
    'expression : NAME'
    try:
        p[0] = names[p[1]]
    except:
        print(f"Undefined variable '{p[1]}'")
        p[0] = 0

# Built-in functions
def p_expression_func(p):
    'expression : NAME LPAREN expression RPAREN'
    try:
        func = getattr(math, p[1])
        p[0] = func(p[3])
    except:
        print(f"Unknown function '{p[1]}'")
        p[0] = 0

def p_error(p):
    print("Syntax error")

parser = yacc.yacc()

# ---------------- RUN ---------------- #

while True:
    try:
        s = input(">> ")
        parser.parse(s)
    except EOFError:
        break