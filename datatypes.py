from dataclasses import dataclass, field
from typing import Union, Any

# EBNF grammar
# expr : func ( expr + )
# func : func names
# expr : data
# data : bool | stri | inte
## expr : vars
## vars : data

@dataclass
class Null:
	
	def __repr__(self):
		return "null()"

@dataclass
class Boolean:
	value: bool
	
	def __postinit__(self):
		self.value = bool(self.value)
	
	def __repr__(self):
		return "true()" if self.value else "false()"
	
	def __hash__(self):
		return self.value.__hash__()
	
	def __bool__(self):
		return bool(self.value)
	
	def __eq__(self, other):
		return self.value == other.value

@dataclass
class List:
	value: list
	
	def __postinit__(self):
		self.value = list(self.value)
		#print(f"valuesfsefdsf{self.value}")
	
	def __repr__(self):
		return f"list({', '.join([str(i) for i in self.value])})"
	
	def __hash__(self):
		return self.value.__hash__()
	
	def __eq__(self, other):
		return self.value == other.value
	
	def __len__(self):
		return self.value.__len__()
	
	def __getitem__(self, index):
		if type(index) != int:
			index = int(index)
		return self.value[int(index)]
	
	def __iter__(self):
		for i in self.value:
			yield i
	
	def __add__(self, other):
		return List(self.value + other.value)
	
	def __bool__(self):
		return bool(self.value)

@dataclass
class String:
	value: str
	
	def __postinit__(self):
		self.value = String(self.value)
	
	def __repr__(self):
		return f"string(\"{self.value}\")"
	
	def __str__(self):
		return self.__repr__()
		#return f"{self.value}"
	
	def __hash__(self):
		return self.value.__hash__()
	
	def __eq__(self, other):
		return self.value == other.value
	
	def __getitem__(self, index):
		if type(index) != int:
			index = int(index)
		return self.value[int(index)]
	
	def __add__(self, other):
		return String(self.value + other.value)
	
	def __bool__(self):
		return bool(self.value)

@dataclass
class Integer:
	value: int
	
	def __postinit__(self):
		self.value = int(self.value)
	
	def __repr__(self):
		return f"integer({self.value})"
	
	def __hash__(self):
		return self.value
	
	def __eq__(self, other):
		return self.value == other.value
	
	def __add__(self, other):
		if type(other) == Float:
			return Float(self.value + other.value)
		return Integer(self.value + other.value)
	
	def __sub__(self, other):
		if type(other) == Float:
			return Float(self.value - other.value)
		return Integer(self.value - other.value)
	
	def __mul__(self, other):
		if type(other) == Float:
			return Float(self.value * other.value)
		return Integer(self.value * other.value)
	
	def __truediv__(self, other):
		return Float(self.value / other.value)
	
	def __mod__(self, other):
		if type(other) == Float:
			return Float(self.value % other.value)
		return Integer(self.value % other.value)
	
	def __pow__(self, other):
		if type(other) == Float:
			return Float(self.value ** other.value)
		return Integer(self.value ** other.value)
	
	def __bool__(self):
		return bool(self.value)
	
	def __int__(self):
		return self.value
	
	def __float__(self):
		return float(self.value)

@dataclass
class Float:
	value: int
	
	def __postinit__(self):
		self.value = float(self.value)
	
	def __repr__(self):
		return f"float({self.value})"
	
	def __hash__(self):
		return self.value
	
	def __eq__(self, other):
		return self.value == other.value
	
	def __add__(self, other):
		return Float(self.value + other.value)
	
	def __sub__(self, other):
		return Float(self.value - other.value)
	
	def __mul__(self, other):
		return Float(self.value * other.value)
	
	def __truediv__(self, other):
		return Float(self.value / other.value)
	
	def __mod__(self, other):
		return Float(self.value % other.value)
	
	def __pow__(self, other):
		return Float(self.value ** other.value)
	
	def __bool__(self):
		return bool(self.value)
	
	def __int__(self):
		return int(self.value)
	
	def __float__(self):
		return self.value

@dataclass
class Variable: #Might ignore
	name: str
	universal: bool = False
	
	def __repr__(self):
		return f"{self.name}()"
	
	def __hash__(self):
		return self.name.__hash__()
	
	def __eq__(self, other):
		return self.name == other

@dataclass
class Lambda:
	params: list
	body: Any
	env: dict = None
	
	def __repr__(self):
		return f"lambda({self.params}, {self.body})"

@dataclass
class Function:
	name: str
	operands: ['Expr']
	freeze: bool = False

	def __repr__(self):
		return f"{self.name}({', '.join([str(i) for i in self.operands])})"
	
	

Expr = Union[Variable, Function]
