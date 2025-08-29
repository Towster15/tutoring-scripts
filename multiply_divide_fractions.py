from random import randint

for i in range(0, 15):
    a = randint(1, 12)
    b = randint(2, 12)
    c = randint(1, 12)
    d = randint(2, 12)
    print(f"{a} / {b} x {c} / {d} = {a*c} / {b*d}")
    #print(f"{a} * {b} = {a*b}")

for i in range(0, 15):
    a = randint(1, 12)
    b = randint(2, 12)
    c = randint(1, 12)
    d = randint(2, 12)
    print(f"{a} / {b} div {c} / {d} = {a*d} / {b*c}")
    #print(f"{a} * {b} = {a*b}")
