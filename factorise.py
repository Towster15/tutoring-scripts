from random import randint, shuffle

times = int(input("how many?"))

question_list = []

for i in range(0, times):
    a = randint(-12, 12)
    b = randint(-12, 12)
    question_list.append(f"(x+{a})(x+{b}), x^2 + {a+b}x + {a*b}")

for i in range(0, times):
    a = randint(-6, 6)
    b = randint(-12, 12)
    c = randint(-6, 6)
    d = randint(-12, 12)
    question_list.append(f"({a}x+{b})({c}x+{d}), {a*c}x^2 + {a*d + c*b}x + {b*d}")

shuffle(question_list)
for q in question_list:
    print(q)