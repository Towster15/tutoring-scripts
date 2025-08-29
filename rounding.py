from random import randint, choice

for i in range(0, 10):
    a = randint(1000, 100000000)
    b = randint(1, 5)
    c = randint(0, 5)
    rndTo = choice(["decimal places", "significant figures"])
    
    try:
        # print(f"A: {a}, C: {c}, {a / (10*c)}")
        print(f"{a / (10**c)} to {b} {rndTo}")
    except ZeroDivisionError:
        # print(f"A: {a}, C: {c}")
        print(f"Round {a} to {b} {rndTo}")
