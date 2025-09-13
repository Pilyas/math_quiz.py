import random
import sympy as sp

def generate_equation():
    x = sp.symbols('x')
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    c = random.randint(1, 10)
    equation = sp.Eq(a*x + b - c ,0)
    return equation


def solve():
    equation = exercice
    solution = sp.solve(equation)
    return solution



score = 0
tries = 0
print("***Welcome to math class***")
service = input("Do you want to solve some equations? (yes/no): ")
while True and tries <= 10:
    tries += 1
    exercice = generate_equation()
    answer = str(solve())[1:-1]
    if service == 'yes':
        question = input('then solve this :' + str(exercice) + '?: ')
        if question == answer:
            score = score +5
            print('well done, yur score =', score)
            continue
        else:
            print("yu got it wrong the true answer is :", answer)
            continue
    elif service == 'no':
        quit()
    else:
        print('invalid input')
        continue


print("yur today score =", score)