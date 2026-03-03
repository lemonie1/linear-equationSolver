from sympy import symbols, Eq, solve, sympify
import re

x, y, z = symbols('x y z')

eq = input("Enter equation: ")

eq = re.sub(r'(\d)([a-zA-Z])', r'\1*\2', eq)
eq = re.sub(r'([a-zA-Z])(\d)', r'\1*\2', eq)
eq = re.sub(r'([a-zA-Z])([a-zA-Z])', r'\1*\2', eq)

if "=" not in eq:
    print("Need an = sign or else this is gonna explode :)")
    exit()

left, right = eq.split("=", 1)

try:
    equation = Eq(sympify(left), sympify(right))
    sol = solve(equation)
    
    if sol:
        print(f"Solution: {sol}")
    else:
        print("No solution")
        
except:
    print("Couldn't parse that, check your equation")
