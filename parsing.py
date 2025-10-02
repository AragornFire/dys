import ply.lex as lex
import ply.yacc as yacc
from datatypes import *

"""
sentence : expr
    expr : INT LPAREN NUM RPAREN
    expr : FLOAT LPAREN NUM RPAREN
	expr : LIST LPAREN operlst RPAREN
    expr : FUNC LPAREN operlst RPAREN
    expr : vars
    expr : STRING LPAREN ANY RPAREN
 operlst : ε
 operlst : expr
 operlst : expr COMMA operlst
    vars : VAR LPAREN RPAREN
"""

tokens = [
	'INT',
	'FLOAT',
	'STRING',
	'LIST',
	'LAMBDA',
	'VAR',
	'FUNC',
	'LPAREN', 'RPAREN',
	'COMMA',
	'NUM',
	'ANY'
]

t_INT = 'integer'
t_FLOAT = 'float'
t_STRING = 'string'
t_LIST = 'list'
t_LAMBDA = 'lambda'
t_FUNC = r'(?!integer|float|string|list|lambda)[a-z]+'
t_VAR = r'[A-Z]+'
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_COMMA = r','
t_ANY = r'\"[\.\\\?\',\(\)\[\]\{\}\:\;!a-zA-Z0-9 ]*\"'

def t_NUM(t):
	r'\-?\d+(\.\d+)?'
	if '.' in t.value:
		t.value = float(t.value)
	else:
		t.value = int(t.value)
	return t

t_ignore = ' \t'

def t_error(t):
	raise SyntaxError(f"Illegal character '{t.value[0]}'")
	t.lexer.skip(1)

lexer = lex.lex()

precedence = (
	('left', 'INT'),
	('left', 'FLOAT'),
	('left', 'STRING'),
	('left', 'LIST'),
	('left', 'LAMBDA'),
	('left', 'FUNC'),
	('left', 'VAR'),
	('left', 'NUM'),
	('left', 'ANY')
)

vardict = {}

global_ast = ""

def p_sentence(p):
	'''sentence : expr'''
	global global_ast
	p[0] = p[1]
	global_ast = p[0]

def p_expr_int(p):
	'''expr : INT LPAREN NUM RPAREN'''
	p[0] = Integer(int(p[3]))

def p_expr_float(p):
	'''expr : FLOAT LPAREN NUM RPAREN'''
	p[0] = Float(float(p[3]))

def p_expr_list(p):
	'''expr : LIST LPAREN operlst RPAREN'''
	p[0] = List(p[3])

def p_expr_str(p):
	'''expr : STRING LPAREN ANY RPAREN'''
	p[0] = String(p[3][1:-1])

def p_expr_lambda(p):
	'''expr : LAMBDA LPAREN LIST LPAREN operlst RPAREN COMMA expr RPAREN'''
	p[0] = Lambda(List(p[5]), p[8])

def p_expr_func(p):
	'''expr : FUNC LPAREN operlst RPAREN'''
	p[0] = Function(p[1], p[3])

def p_expr_vars(p):
	'''expr : vars'''
	p[0] = p[1]

def p_operlst(p):
	'''operlst : 
			   | expr
			   | expr COMMA operlst'''
	if len(p) == 1:
		p[0] = []
	elif len(p) == 2:
		p[0] = [p[1]]
	else:
		p[0] = [p[1]] + p[3]

def p_vars(p):
	'''vars : VAR LPAREN operlst RPAREN'''
	p[0] = Variable(p[1], p[3])

def p_error(p):
	if p:
		print(f"Syntax error at '{p.value}'")
	else:
		print("Syntax error at EOF")

parser = yacc.yacc()
