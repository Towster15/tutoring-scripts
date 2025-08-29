from random import randint

for i in range(0, 6):
    a = randint(-10, 10)
    b = randint(-5, 5)
    c = randint(-10, 10)
    d = randint(-10, 10)
    e = randint(-5, 5)
    f = randint(-10, 10)

    print(f"{a}({b}x+{c}) + {d}({e}x+{f})")

for i in range(0, 6):
    a = randint(-10, 10)
    b = randint(-5, 5)
    c = randint(-10, 10)

    print(f"{a}x({b}x+{c})")

for i in range(0, 6):
    b = randint(-5, 5)
    c = randint(-10, 10)
    e = randint(-5, 5)
    f = randint(-10, 10)

    print(f"({b}x+{c})({e}x+{f})")

for i in range(0, 6):
    a = randint(-5, 5)
    b = randint(-10, 10)
    c = randint(-5, 5)
    d = randint(-10, 10)
    e = randint(-5, 5)
    f = randint(-10, 10)

    # print(f"({a}x+{b})({c}x+{d})({e}x+{f})")
    print(f"({a*c}x^2+{b*c + a*d}x+{b*d})({e}x+{f})")
