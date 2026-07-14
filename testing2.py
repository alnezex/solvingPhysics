import sympy as sp
import typing
class Test:
    def __init__(self, vars, formula):
        self.__dict__.update({var: sp.symbols(var) for var in vars})

        



        self.eq = sp.Eq(self.__dict__['T'], 2 * self.pi * sp.sqrt(self.l / self.g))

    def solveforwith(self, what, uknow: typing.Dict): # {l: 4, pi: 30, T: 40}
        solved = sp.solve(self.eq, self.__dict__[what])[0]
        print(solved.subs({key: value for key, value in uknow.items()}))

    


    # def showDict(self):
    #     print(self.__dict__)

    # def whatiwant(self, want):
    #     print(self.__dict__[want])
    # def solveforwant(self, want):
    #     print(sp.solve(self.eq, self.__dict__[want])[0])

    





test = Test(["T", "pi", "l", "g"], "T = 2 * pi * sp.sqrt(l / g)")
# # test.solveforl()
# test.showDict()
# test.whatiwant("eq")
# test.solveforwant('pi')

test.solveforwith('l', {'T': 3, 'pi': 3, 'g':100})