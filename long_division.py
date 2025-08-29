from random import randint

for i in range(0, 5):
    a = randint(10, 100000)
    b = randint(3, 12)
    print(f"{a/1000*b} / {b} = {a/1000}")