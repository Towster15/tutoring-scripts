from random import randint, choice

for i in range (0, 10):
    sf = randint(1, 5)
    num = randint(1, 1000000)
    div = choice([10000, 100000, 1000000])
    print(f"{num/div} to {sf} sf")