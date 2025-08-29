from random import randint

for i in range(0, 20):
    if i < 10:
        a = 1
    else:
        a = randint(1, 5)
    b = randint(-9, 9)
    c = randint(-100, 100)

    print(f"Completed square: {a}(x + {b})^2 + {c}")
    print(f"Quadratic: {a}x^2 + {2*a*b}x + {c + a*(b**2)}\n")
