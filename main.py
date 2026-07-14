import sympy as sp
import typing
import math

# T, pi, l, g = sp.symbols('T, pi, l, g')

# eq = sp.Eq(T, 2*pi*math.sqrt(l/g))

# print(sp.solve(eq, l))
# """T = 2 * pi * sqrt(l / g)"""









data = {
    "Равномерное движение": {
        "Скорость": (["v", "s", "t"], "v = s / t")
    },
    "Равноускоренное движение": {
        "Ускорение": (["a", "v", "v0", "t"], "a = (v - v0) / t"),
        "Перемещение": (["s", "v0", "t", "a"], "s = v0 * t + (a * t**2) / 2")
    },
    "Движение по окружности": {
        "Линейная скорость": (["v", "R", "T"], "v = (2 * pi * R) / T")
    },
    "Плотность вещества": {
        "Плотность": (["rho", "m", "V"], "rho = m / V")
    },
    "Законы Ньютона": {
        "Второй закон Ньютона": (["F", "m", "a"], "F = m * a")
    },
    "Силы в природе": {
        "Сила упругости (Закон Гука)": (["F_упр", "k", "x"], "F_упр = k * x"),
        "Сила трения скольжения": (["F_тр", "mu", "N"], "F_тр = mu * N"),
        "Закон всемирного тяготения": (["F", "G", "m1", "m2", "r"], "F = G * (m1 * m2) / r**2")
    },
    "Импульс": {
        "Импульс тела": (["p", "m", "v"], "p = m * v"),
        "Закон сохранения импульса": (["m1", "v1", "m2", "v2", "v1_prime", "v2_prime"], "m1*v1 + m2*v2 = m1*v1_prime + m2*v2_prime")
    },
    "Давление": {
        "Давление твердого тела": (["p", "F", "S"], "p = F / S"),
        "Гидростатическое давление": (["p", "rho", "g", "h"], "p = rho * g * h")
    },
    "Закон Архимеда": {
        "Выталкивающая сила": (["F_А", "rho_ж", "g", "V_погр"], "F_А = rho_ж * g * V_погр")
    },
    "Правило рычага": {
        "Момент силы": (["M", "F", "d"], "M = F * d"),
        "Равновесие рычага": (["F1", "d1", "F2", "d2"], "F1 * d1 = F2 * d2")
    },
    "Работа и мощность": {
        "Механическая работа": (["A", "F", "s"], "A = F * s"),
        "Мощность": (["N", "A", "t"], "N = A / t")
    },
    "Энергия и КПД": {
        "Кинетическая энергия": (["E_к", "m", "v"], "E_к = (m * v**2) / 2"),
        "Потенциальная энергия": (["E_п", "m", "g", "h"], "E_п = m * g * h"),
        "Коэффициент полезного действия": (["eta", "A_пол", "A_затр"], "eta = (A_пол / A_затр) * 100")
    },
    "Тепловые явления": {
        "Нагревание и охлаждение": (["Q", "c", "m", "delta_t"], "Q = c * m * delta_t"),
        "Сгорание топлива": (["Q", "q", "m"], "Q = q * m"),
        "Плавление и кристаллизация": (["Q", "lambd", "m"], "Q = lambd * m"),
        "Парообразование и конденсация": (["Q", "L", "m"], "Q = L * m"),
        "КПД теплового двигателя": (["eta", "Q1", "Q2"], "eta = (Q1 - Q2) / Q1 * 100")
    },
    "Электрический ток": {
        "Сила тока": (["I", "q", "t"], "I = q / t"),
        "Закон Ома": (["I", "U", "R"], "I = U / R"),
        "Сопротивление проводника": (["R", "rho_уд", "l", "S"], "R = rho_уд * l / S"),
        "Работа тока": (["A", "I", "U", "t"], "A = I * U * t"),
        "Мощность тока": (["P", "I", "U"], "P = I * U"),
        "Закон Джоуля-Ленца": (["Q", "I", "R", "t"], "Q = I**2 * R * t")
    },
    "Последовательное соединение": {
        "Общее сопротивление": (["R_общ", "R1", "R2"], "R_общ = R1 + R2")
    },
    "Parallelное соединение": {
        "Общее сопротивление": (["R_общ", "R1", "R2"], "1/R_общ = 1/R1 + 1/R2")
    },
    "Колебания и волны": {
        "Период колебаний": (["T", "t", "N"], "T = t / N"),
        "Частота колебаний": (["nu", "T"], "nu = 1 / T"),
        "Период нитяного маятника": (["T", "l", "g"], "T = 2 * pi * sqrt(l / g)"),
        "Период пружинного маятника": (["T", "m", "k"], "T = 2 * pi * sqrt(m / k)"),
        "Скорость волны": (["v", "lambd", "nu"], "v = lambd * nu")
    },
    "Оптика": {
        "Закон преломления": (["alpha", "gamma", "n"], "sin(alpha) / sin(gamma) = n"),
        "Оптическая сила линзы": (["D", "F"], "D = 1 / F"),
        "Формула тонкой линзы": (["F", "d", "f"], "1/F = 1/d + 1/f")
    }
}


"""На вход Основная тема, потом подтема, потом известные данные, и программа выводит ответ"""

class Expretor:
    def __init__(self, variables: list, formula: str):
        from sympy.parsing.sympy_parser import parse_expr

        self.__dict__.update({var: sp.symbols(var) for var in variables})

        custom_globals = sp.__dict__.copy()
        custom_globals['pi'] = sp.Float(math.pi)

        form_info = formula.split(' = ')

        self.eq = sp.Eq(parse_expr(form_info[0], global_dict=custom_globals, local_dict=self.__dict__), parse_expr(form_info[1], global_dict=custom_globals, local_dict=self.__dict__))

    def solveFor(self, var):
        return sp.solve(self.eq, var)[0]
    
    def solve_for_with(self, var_for, have: typing.Dict[str: float]):
        return self.solveFor(var_for).subs(have)
    










def choose(d: typing.Dict):
    
    choices = {}
    number = 0
    for topic in d.keys():
        print(f'{number}. {topic}')
        choices[number] = topic
        number += 1
    topic_number = input('Выберите и напишите номер: ')

    if topic_number.isdigit() and int(topic_number) in choices.keys():
        return choices[int(topic_number)]

    else:
        return False



main_topic = choose(data)
if main_topic:
    sub_topic = choose(data[main_topic])
    if sub_topic:
        exp = Expretor(data[main_topic][sub_topic][0], data[main_topic][sub_topic][1])
        print(f'Отлично, ты выбрал {sub_topic}')
        print(f'\n')
        user_want = input(f'Напиши мне, что тебе надо найти из этого ({''.join([(var + ' ') for var in data[main_topic][sub_topic][0]])}): ')
        user_have_var = []

        for var in data[main_topic][sub_topic][0]:
            if var != user_want:
                user_have_var.append(var)
        user_have = input(f'Отлично!!! Теперь напиши через пробел значения этих известных тебе переменных, СООТВЕТСТВЕННО\n({"".join([(var + ' ') for var in user_have_var])}): ')
        vars_have = {}
        for i in range(len(user_have_var)):
            vars_have[user_have_var[i]] = user_have.split(' ')[i]
        
        
        print('Теперь осталось выбрать че вы хотите от меня: ')
        ch  = input(f'0. Выразить вашу переменную из этой формулы : {data[main_topic][sub_topic][1]}\n1. Посчитать искомую величину по имеющимся значениям')
        if ch == '0':
            print(exp.solveFor(user_want))
        elif ch == '1':
            print(exp.solve_for_with(user_want, vars_have))














    else:
        print('Вы ввели чет не правильно2')
    
else:
    print('Вы ввели чет не правильно1')