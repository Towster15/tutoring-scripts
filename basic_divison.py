from random import randint

for i in range(0, 15):
    a = randint(2, 12)
    b = randint(2, 12)
    c = 0 #randint(0, 4)
    print(f"{(a*b) / (10**c)} / {b}")