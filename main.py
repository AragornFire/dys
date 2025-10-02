import re
from datatypes import *
import parsing
import interpreter
from random import choices

translated_string = ""

def concrete2abstract(s: str, parser) -> Expr:
	pattern = re.compile("[^ \t]+")
	if pattern.search(s):
		try:
			parser.parse(s)
			return parsing.global_ast, parsing.vardict
		except Exception as e:
			print("Unknown error occured (likely syntax)")
			raise e
	return None

"""


 ╔╦══
╔╬╣
╠╬╣
╚╬╣
 ╚╩══

      ╔╗
      ╠╣
 ╔╦╦╦╗╠╣  ╔╗    ╔╗   ╔╦╦╦╦╦╗
╔╬╩╩╩╝╠╣  ╠╣    ╠╣  ╔╬╩╩╩╩╩╝
╠╣    ╠╣  ╠╣    ╠╣  ╠╣╔══╗╔╗
╠╣    ╠╣  ╠╣    ╠╣  ╚╝╚══╝╠╣
╚╬╦╦╦╦╬╝  ╚╬╦╦╦╗╠╣  ╔╦╦╦╦╦╬╝
 ╚╩╩╩╩╝    ╚╩╩╩╝╠╣  ╚╩╩╩╩╩╝
          ╔╦╦╦╦╦╬╝
          ╚╩╩╩╩╩╝

  ╔╦╦╗   ╔╗                   ╔╦╦╗
 ╔╬╩╩╝   ╠╣                   ╚╩╬╣
 ╠╣ ╔╦╦╦╗╠╣  ╔╗    ╔╗   ╔╦╦╦╦╦╗ ╠╣
 ╠╣╔╬╩╩╩╝╠╣  ╠╣    ╠╣  ╔╬╩╩╩╩╩╝ ╠╣
╔╬╝╠╣    ╠╣  ╠╣    ╠╣  ╠╣╔══╗╔╗ ╠╣
╚╬╗╠╣    ╠╣  ╠╣    ╠╣  ╚╝╚══╝╠╣ ╠╣
 ╠╣╚╬╦╦╦╦╬╝  ╚╬╦╦╦╗╠╣  ╔╦╦╦╦╦╬╝ ╠╣
 ╠╣ ╚╩╩╩╩╝    ╚╩╩╩╝╠╣  ╚╩╩╩╩╩╝  ╠╣
 ╚╬╦╦╗       ╔╦╦╦╦╦╬╝         ╔╦╬╣
  ╚╩╩╝       ╚╩╩╩╩╩╝          ╚╩╩╝

Do you sink it's functional?

do
you
sink it's
Functional
"""

white = "\033[97m"
red = "\033[31m"
blue = "\033[34m"
gold = "\033[33m"
purple = "\033[35m"
green = "\033[32m"

kleurlist = choices([red, blue, gold, purple, green], k=4)

kleur1 = kleurlist[0]
kleur2 = kleurlist[1]
kleur3 = kleurlist[0]
kleur4 = kleurlist[2]
kleur5 = kleurlist[3]

logo = [
f"""\
{kleur1}  ╔╦╦╗{kleur2}   ╔╗ {kleur4}          {kleur5}       {kleur3}╔╦╦╦╗
{kleur1} ╔╬╩╩╝{kleur2}   ╠╣ {kleur4}          {kleur5}       {kleur3}╚╩╩╬╣
{kleur1} ╠╣{kleur2} ╔╦╦╦╗╠╣ {kleur4} ╔╗    ╔╗ {kleur5}  ╔╦╦╦╦╦╗ {kleur3}╠╣
{kleur1} ╠╣{kleur2}╔╬╩╩╩╝╠╣ {kleur4} ╠╣    ╠╣ {kleur5} ╔╬╩╩╩╩╩╝ {kleur3}╠╣
{kleur1}╔╬╝{kleur2}╠╣    ╠╣ {kleur4} ╠╣    ╠╣ {kleur5} ╠╣╔══╗╔╗ {kleur3}╠╣
{kleur1}╚╬╗{kleur2}╠╣    ╠╣ {kleur4} ╠╣    ╠╣ {kleur5} ╚╝╚══╝╠╣ {kleur3}╠╣
{kleur1} ╠╣{kleur2}╚╬╦╦╦╦╬╝ {kleur4} ╚╬╦╦╦╗╠╣ {kleur5} ╔╦╦╦╦╦╬╝ {kleur3}╠╣
{kleur1} ╠╣{kleur2} ╚╩╩╩╩╝  {kleur4}  ╚╩╩╩╝╠╣ {kleur5} ╚╩╩╩╩╩╝  {kleur3}╠╣
{kleur1} ╚╬╦╦╗{kleur2}      {kleur4} ╔╦╦╦╦╦╬╝ {kleur5}       {kleur3}╔╦╦╬╣
{kleur1}  ╚╩╩╝{kleur2}      {kleur4} ╚╩╩╩╩╩╝  {kleur5}       {kleur3}╚╩╩╩╝{white}"""]

opentxt = [
"""╔════════════════════════════════╗
║    Welcome to dysFunc{iona]    ║
╚════════════════════════════════╝"""]

def printintro():
	
	for line in logo:
		print(line)
	
	for line in opentxt:
		print(line)

linebuffer = ""
kleur = "\033[32m"

def interpretLine(line, printing: bool = True):
	global linebuffer
	line = line[:-1]
	if not line: return True
	if line[-1] == '\\':
		linebuffer += line[:-1]
		if printing: print(kleur+'{  ]> \033[97m', flush=True, end='')
	else:
		line = linebuffer + line
		linebuffer = ""
		try:
			hold = concrete2abstract(line, parsing.parser)
			#print(hold)
			if hold:
				ast, temp = hold
				#print(temp)
				interpreter.envstack[-1].update(temp)
				#print(interpreter.envstack)
			#print(envstack[-1])
				if ast:
					evaled = interpreter.eval1(ast)
					if printing: print(evaled.__repr__())
					translated_string = ""
				else:
					print(f"{line} is not a program")
		except SyntaxError as e:
			print(f'"{line}" contains lexical units which are not lexemes and, thus, is not a program. {e}')
		except EOFError:
			sys.exit(0)
		except Exception as e:
			print(e)
			#print(interpreter.debug)
		#	sys.exit(-1)
		if printing: print(kleur+'{]> \033[97m', flush=True, end='')

def main():
	import sys
	global parser
	global translated_string
	global kleur
	
	lineno = 0
	
	#print(kleur, flush=True, end='')
	printintro()
	debug = False
	
	for arg in sys.argv:
		if arg[-4:] == '.dys':
			with open(arg, 'r') as file:
				for line in file:
					print(interpretLine(line, False))
	
	if '-d' in sys.argv:
		kleur = "\033[35m"
		interpreter.debug = True
	if '-i' in sys.argv:
		#kleur = "\033[34m"
		print(kleur+"{]> \033[97m", flush=True, end='')
	
	for line in sys.stdin:
		interpretLine(line)

main()
