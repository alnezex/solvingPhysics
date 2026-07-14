# import sympy as sp
# import typing
# import math
# """T = 2 * pi * sqrt(l / g)"""

# # T, pi, l, g = sp.symbols('T, pi, l, g')

# # eq = sp.Eq(T, 2*pi*sp.sqrt(l/g))

# # red = sp.solve(eq, l)[0]


# # res = red.subs({T: 4, pi: math.pi, g: 8})
# # print(res)

# class Test:
#     def __init__(self, vars, formula):
#         from sympy.parsing.sympy_parser import parse_expr
#         import math

#         custom_globals = sp.__dict__.copy()
#         custom_globals['pi'] = sp.Float(math.pi)
#         self.__dict__.update({var: sp.symbols(var) for var in vars})
        
#         form_info = formula.split(' = ')
#         print(form_info[0])
#         print(form_info[1].split(' '))
#         self.eq = sp.Eq(parse_expr(form_info[0], global_dict=custom_globals), parse_expr(form_info[1], global_dict=custom_globals))

#     def solveforwith(self, what, uknow: typing.Dict): # {l: 4, pi: 30, T: 40}
#         solved = sp.solve(self.eq, self.__dict__[what])[0]
#         print(solved.subs({key: value for key, value in uknow.items()}))

    





# test = Test(["T", "pi", "l", "g"], "T = 2 * pi * sqrt(l / g)")
# test.solveforwith('l', {'T': 3, 'g':100})


import sympy
import math

print(math.sin(14))
