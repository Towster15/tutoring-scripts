from random import randint

import matplotlib.pyplot as plt
import matplotlib
import os

# Runtime Configuration Parameters
matplotlib.rcParams["mathtext.fontset"] = "cm"


def save_img(exp, n):
    latex_expression = exp  # r"$e^{i\pi}+1=0$"
    # fig = plt.figure(figsize=(3, 0.5))  # Dimensions of figsize are in inches
    fig = plt.figure(figsize=(3, 0.5), dpi=200)
    text = fig.text(
        x=0.5,  # x-coordinate to place the text
        y=0.5,  # y-coordinate to place the text
        s=latex_expression,
        horizontalalignment="center",
        verticalalignment="center",
        fontsize=16,
    )

    # plt.show()
    plt.savefig(os.path.join(os.getcwd(), f"quadratic/quadratic_{n}.png"))


for i in range(1, 11):
    b = 0
    d = 0
    while b == 0:
        b = randint(-10, 10)
    while d == 0:
        d = randint(-10, 10)

    print(f"{i}. x^2 + {d + b}x + {b*d} = (x + {b})(x + {d})")
    t2 = d + b
    t3 = b * d
    if t2 > 0:
        t2 = f"+{t2}"
    if t3 > 0:
        t3 = f"+{t3}"
    if t2 == 0:
        save_img(rf"$Ex{i}.\ x^2 {t3}=0$", i)
    else:
        save_img(rf"$Ex{i}.\ x^2 {t2}x {t3}=0$", i)

for i in range(11, 21):
    a = 0
    b = 0
    c = 1
    d = 0
    while a == 0:
        a = randint(1, 6)
    while b == 0:
        b = randint(-10, 10)
    while c == 0:
        c = randint(1, 6)
    while d == 0:
        d = randint(-10, 10)

    print(f"{i}. {a*c}x^2 + {a*d + b*c}x + {b*d} = ({a}x + {b})({c}x + {d})")
    t1 = a * c
    t2 = a * d + b * c
    t3 = b * d
    if t2 > 0:
        t2 = f"+{t2}"
    if t3 > 0:
        t3 = f"+{t3}"
    if t2 == 0:
        save_img(rf"$Ex{i}.\ {t1}x^2 {t3}=0$", i)
    else:
        save_img(rf"$Ex{i}.\ {t1}x^2 {t2}x {t3}=0$", i)
