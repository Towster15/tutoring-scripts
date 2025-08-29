from random import randint
# from random import 

import matplotlib.pyplot as plt
import matplotlib
import os

# Runtime Configuration Parameters
matplotlib.rcParams["mathtext.fontset"] = "cm"


def save_img(exp, n):
    latex_expression = exp  # r"$e^{i\pi}+1=0$"
    fig = plt.figure(figsize=(5, 1), dpi=200)
    text = fig.text(
        x=0.5,  # x-coordinate to place the text
        y=0.5,  # y-coordinate to place the text
        s=latex_expression,
        horizontalalignment="center",
        verticalalignment="center",
        fontsize=16,
    )

    plt.savefig(os.path.join(os.getcwd(), f"indices/{n}.png"))
    plt.close()


for i in range(1, 26):
    a = 0
    b = randint(2, 10)
    c = 0
    d = randint(2, 10)
    e = randint(2, 10)
    f = randint(2, 10)
    while a in [-1, 0, 1]:
        a = randint(-10, 10)
    while c in [-1, 0, 1]:
        c = randint(-10, 10)

    start = rf"{i}.\:Find\:x:\:\:"
    if i < 5:
        save_img(rf"${start}x = a^{{ {b} }} ", i)
    elif i < 10:
        save_img(rf"${start}\frac{{ {a} }}{{ {c} + \sqrt{{{d}}} }}$", i)
    elif i > 20:
        save_img(
            rf"${start}\frac{{ {a} + \sqrt{{{b * e}}} }}{{ {c} + \sqrt{{{d * f}}} }}$",
            i,
        )
    else:
        save_img(rf"${start}\frac{{ {a} + \sqrt{{{b}}} }}{{ {c} + \sqrt{{{d}}} }}$", i)
