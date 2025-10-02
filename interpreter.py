from typing import Union, List
from datatypes import *
from sys import exit

envstack = [{}]

#seteval(NINE(), impersonate(buffer(DELAY()), list(add(integer(4),integer(5)))))

# Test lambda functions
#set(DELAY(), lambda(list(VAL()),lambda(list(),VAL())))

# Test function passing
#apply(lambda(list(F(), X()), vape(F(), list(X()))), list(lambda(list(Y()), mul(eval(Y()), eval(Y()))), integer(5)))

def checkOperLength(operlen, name, operands):
	if type(operlen) == list:
		if len(operlen) == 1:
			if len(operands) < operlen[0]:
				raise TypeError(f"{name}() takes over {operlen[0]} operands ({len(operands)} given)")
		else:
			if len(operands) < operlen[0] or operlen[1] < len(operands):
				raise TypeError(f"{name}() takes between {operlen[0]} and {operlen[1]} operands ({len(operands)} given)")
	elif len(operands) != operlen:
		raise TypeError(f"{name}() takes {operlen} operands ({len(operands)} given)")

def checkOperType(operand, name, opertype):
	#print(operand)
	if type(opertype) == list:
		if type(operand) not in opertype:
			raise ValueError(f"{name} expected {opertype} but {type(operand)} given")
	elif type(operand) != opertype:
		raise ValueError(f"{name} expected {opertype} but {type(operand)} given")

debug = False

def eval1(expr: Expr):
	global envstack
	
	match str(type(expr)):
		case "<class 'datatypes.Null'>":
			if debug: print("\033[96mChecking Null\033[97m")
			return expr
		case "<class 'datatypes.Boolean'>":
			if debug: print("\033[96mChecking Boolean\033[97m")
			return expr
		case "<class 'datatypes.String'>":
			if debug: print("\033[96mChecking String\033[97m")
			return expr
		case "<class 'datatypes.Integer'>":
			if debug: print("\033[96mChecking Integer\033[97m")
			return expr
		case "<class 'datatypes.Float'>":
			if debug: print("\033[96mChecking Float\033[97m")
			return expr
		case "<class 'datatypes.List'>":
			if debug: print("\033[96mChecking List\033[97m")
			
			return expr
		case "<class 'datatypes.Variable'>":
			if debug: print("\033[96mChecking Variable\033[97m")
			iterdir = -1
			if expr.universal:
				iterdir = 1
			
			for env in envstack[::iterdir]:
				if expr.name in env:
					return env[expr.name]
			else:
				raise ValueError(f"No variable {expr.name}")
		case "<class 'datatypes.Lambda'>":
			if debug: print("\033[96mChecking Lambda\033[97m")
			return expr
		case "<class 'datatypes.Function'>":
			if debug: print("\033[96mChecking Function\033[97m")
			
			name = expr.name
			if expr.freeze:
				return expr
			elif name == 'set':
				print(f"Setting {expr.operands[0]}...")
				checkOperLength(2, name, expr.operands)
				checkOperType(expr.operands[0], name, Variable)
				
				envstack[-1][expr.operands[0]] = expr.operands[1]
			elif name == 'seteval':
				checkOperLength(2, name, expr.operands)
				checkOperType(expr.operands[0], name, Variable)
				if isinstance(expr.operands[1], Function) and expr.operands[1].name != 'holdeval':
					hold = eval1(expr.operands[1])
				
				envstack[-1][expr.operands[0]] = expr.operands[1]
			elif name == 'universal':
				checkOperLength(2, name, expr.operands)
				checkOperType(expr.operands[0], name, Variable)
				
				envstack[0][expr.operands[0]] = expr.operands[1]
			elif name == 'broadcast':
				checkOperLength(2, name, expr.operands)
				checkOperType(expr.operands[0], name, Variable)
				
				for env in envstack:
					env[expr.operands[0]] = expr.operands[1]
			elif name == 'applyroute':
				checkOperLength(2, name, expr.operands)
				
				typer = type(expr.operands[0])
				if typer == Function:
					return eval1(Function('impersonate', expr.operands))
				if typer == Variable:
					return eval1(Function('vape', expr.operands))
				else: # Lambda
					return eval1(Function('apply', expr.operands))
			elif name == 'impersonate': # Functions only
				checkOperLength(2, name, expr.operands)
				
				checkOperType(expr.operands[0], name, Function)
				func = expr.operands[0]
				if func.name == 'func':
					func = eval1(func)
				args = expr.operands[1]
				
				#print(f"Impersonating {args} to {func}")
				checkOperType(func, name, Function) # Dedicated to variables
				checkOperType(args, name, List)
				
				if func.name == 'buffer':
					hold = eval1(func)
					if isinstance(hold, Function):
						return eval1(Function(hold.name, args))
					else:
						return eval1(Function('applyroute', [hold, args]))
				else:
					return eval1(Function(func.name, args))
			elif name == 'vape':
				checkOperLength(2, name, expr.operands)
				
				func = expr.operands[0]
				args = expr.operands[1]
				#print(f"Vaping {args} to {func}")
				checkOperType(func, name, Variable) # Dedicated to variables
				checkOperType(args, name, List)

				hold = eval1(func) # Grab the variable 
				return eval1(Function('applyroute', [hold, args]))
			elif name == 'apply':
				checkOperLength(2, name, expr.operands)
				
				func = expr.operands[0]
				args = expr.operands[1]
				#print(f"Apply {args} to {func}")
				checkOperType(func, name, Lambda) # Function and Variable no longer supported by this function
				checkOperType(args, name, List)
				
				if len(func.params) == len(args): # Assume it is Lambda
					if func.env:
						envstack.append(func.env)
					else:
						envstack.append({func.params[i]: args[i] for i in range(len(args))})
					temp = eval1(func.body)
					env = envstack.pop()
					if isinstance(temp, Lambda):
						temp.env = env
					return temp
				
				"""
				if isinstance(func, Function):
					if func.name == 'holdeval':
						hold = eval1(func)
						if isinstance(hold, Function):
							return eval1(Function(hold.name, args))
						else:
							return eval1(Function('apply', [hold, args]))
					else:
						return eval1(Function(func.name, args))
				elif isinstance(func, Variable):
					hold = eval1(func)
					return eval1(Function('apply', [hold, args]))
				else: # Must be Lambda
				"""
			elif name == 'for':
				checkOperLength(3, name, expr.operands)
				tempvars = expr.operands[0]
				bodylist = eval1(expr.operands[1])
				behavior = expr.operands[2]
				checkOperType(tempvars, name, Variable)
				checkOperType(bodylist, name, List)
				# Last one doesn't need checking
				
				envstack.append({tempvars: None})
				for i in bodylist:
					eval1(Function('set', [tempvars, i]))
					eval1(Function('applyroute', [behavior, List([eval1(tempvars)])]))
				envstack.pop()
			else:
				operands = [eval1(i) for i in expr.operands]
				
				match name:
					# Data
					case 'null':
						checkOperLength(0, name, operands)
						
						return Null()
					case 'true':
						checkOperLength(0, name, operands)
						
						return Boolean(True)
					case 'false':
						checkOperLength(0, name, operands)
						
						return Boolean(False)
					case 'boolean':
						checkOperLength(1, name, operands)
						
						return Boolean(operands[0])
					case 'list': #No type or length checking needed
						return List(operands)
					#Boolean
					case 'and':
						checkOperLength(2, name, operands)
						operand0 = eval1(operands[0])
						operand1 = eval1(operands[1])
						checkOperType(operand0, name, Boolean)
						checkOperType(operand1, name, Boolean)
						
						return Boolean(operand0 and operand1)
					case 'or':
						checkOperLength(2, name, operands)
						checkOperType(operands[0], name, Boolean)
						checkOperType(operands[1], name, Boolean)
						
						return Boolean(operands[0] or operands[1])
					case 'not':
						checkOperLength(1, name, operands)
						checkOperType(operands[0], name, Boolean)
						
						return Boolean(not eval1(expr.operands[0]))
					case 'equals':
						checkOperLength(2, name, operands)
						checkOperType(operands[0], name, Boolean)
						checkOperType(operands[1], name, Boolean)
						
						return Boolean(eval1(expr.operands[0]) == eval1(expr.operands[1]))
					#Integer
					case 'add':
						checkOperLength(2, name, operands)
						checkOperType(operands[0], name, [Integer, Float])
						checkOperType(operands[1], name, [Integer, Float])
						
						return operands[0] + operands[1]
					case 'sub':
						checkOperLength(2, name, operands)
						checkOperType(operands[0], name, [Integer, Float])
						checkOperType(operands[1], name, [Integer, Float])
						
						return operands[0] - operands[1]
					case 'mul':
						checkOperLength(2, name, operands)
						checkOperType(operands[0], name, [Integer, Float])
						checkOperType(operands[1], name, [Integer, Float])
						
						return operands[0] * operands[1]
					case 'div':
						checkOperLength(2, name, operands)
						checkOperType(operands[0], name, [Integer, Float])
						checkOperType(operands[1], name, [Integer, Float])
						
						return operands[0] / operands[1]
					case 'mod':
						checkOperLength(2, name, operands)
						checkOperType(operands[0], name, [Integer, Float])
						checkOperType(operands[1], name, [Integer, Float])
						
						return operands[0] % operands[1]
					case 'exp':
						checkOperLength(2, name, operands)
						checkOperType(operands[0], name, [Integer, Float])
						checkOperType(operands[1], name, [Integer, Float])
						
						return operands[0] ** operands[1]
					#String
					case 'charat':
						checkOperLength(2, name, operands)
						checkOperType(operands[0], name, String)
						checkOperType(operands[1], name, Integer)
						
						return operands[0][expr.operands[1]]
					case 'concat':
						checkOperLength([2], name, operands)
						for op in operands:
							checkOperType(op, name, String)
						
						return String(sum(operands, start=String('')))
					#List
					case 'index':
						checkOperLength(2, name, operands)
						checkOperType(operands[0], name, List)
						checkOperType(operands[1], name, Integer)
						
						return operands[0][operands[1]]
					case 'append':
						checkOperLength([2], name, operands)
						for op in operands:
							checkOperType(op, name, List)
						
						return List(sum(operands, start=List([])))
					case 'range':
						checkOperLength([1,3], name, operands)
						for op in operands:
							checkOperType(op, name, Integer)
						start = 0
						end = operands[0]
						step = 1
						length = len(operands)
						if length == 1:
							pass
						elif length == 2:
							start = operands[0]
							end = operands[1]
						else:
							start = operands[0]
							end = operands[1]
							step = operands[2]
						
						return List([Integer(i) for i in range(int(start),int(end),int(step))])
					#Pro Gamer Moves
					case 'delay':
						checkOperLength(1, name, operands)
						
						return Lambda(List([]), operands[0])
					case 'force':
						checkOperLength(1, name, operands)
						checkOperType(operands[0], name, Lambda)
						
						return eval1(Function('apply', [operands[0], List([])]))
					case 'cinema':
						checkOperLength(0, name, operands)
						
						print("ΦΔ\nΞΨ")
					#Logic
					case 'if':
						checkOperLength(3, name, operands)
						checkOperType(operands[0], name, Boolean)
						
						if bool(operands[0]):
							return eval1(operands[1])
						else:
							return eval1(operands[2])
					#Files
					case 'get':
						checkOperLength(1, name, operands)
						checkOperType(operands[0], name, String)
						
						james = []
						with open(operands[0].value, 'r') as file:
							for line in file:
								james.append(String(line[:-1]))
						return List(james)
					#Meta
					case 'func':
						checkOperLength(1, name, operands)
						checkOperType(operands[0], name, String)
						
						return Function(operands[0].value, [], freeze=True)
					case 'burrow':
						checkOperLength(0, name, operands)
						
						envstack.append({})
					case 'surface':
						checkOperLength(0, name, operands)
						
						if len(envstack) == 1:
							envstack = [{}]
						else:
							envstack.pop()
					case 'perform':
						checkOperLength(1, name, operands)
						
						print(operands[0])
					case 'eval':
						checkOperLength(1, name, operands)
						
						return eval1(operands[0])
					case 'buffer':
						checkOperLength(1, name, operands)
						
						return operands[0]
					case 'env':
						checkOperLength(0, name, operands)
						
						print(envstack)
					case 'skedaddle':
						exit(0)
					case 'help':
						checkOperLength(1, name, operands)
						checkOperType(operands[0], name, String)
						
						match operands[0].value:
							case 'burrow':
								print("Adds a new environment onto the stack")
								return "burrow()"
							case 'surface':
								print("Removes an environment from the stack, or resets it")
								return "surface()"
							case 'perform':
								print("Prints the value asked")
								return "perform(string(\"Hello World!\")"
							case 'eval':
								print("Gives the plain evaluation of the contents, good for evaluating unevaluated variables")
								return "eval(index(list(integer(1), integer(2), integer(3)), integer(1)))"
							case 'buffer':
								print("Marks a function for delayed evaluation, for impersonate")
								return "buffer(index())"
							case 'skedaddle':
								print("A standard exit function")
								return "skedaddle()"
							case 'help':
								print("Gives details on the given function")
								return "help(string(\"skedaddle\")"
							case _:
								return f"Function {operands[0].value} unknown"
					case _:
						#print(debug)
						raise ValueError(f"Function {expr.name} unknown")
		case _:
			raise TypeError(f"Unknown expression of type {type(expr)}")

