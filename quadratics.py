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

# 1. x^2 + 4x + -12 = (x + 6)(x + -2)
# 2. x^2 + 13x + 30 = (x + 10)(x + 3)
# 3. x^2 + -1x + -42 = (x + -7)(x + 6)
# 4. x^2 + -12x + 35 = (x + -5)(x + -7)
# 5. x^2 + -3x + 2 = (x + -1)(x + -2)
# 6. x^2 + 4x + -60 = (x + -6)(x + 10)
# 7. x^2 + 12x + 35 = (x + 5)(x + 7)
# 8. x^2 + 0x + -81 = (x + 9)(x + -9)
# 9. x^2 + 1x + -20 = (x + -4)(x + 5)
# 10. x^2 + 3x + -40 = (x + -5)(x + 8)
# 11. -18x^2 + -39x + -18 = (3x + 2)(-6x + -9)
# 12. -24x^2 + 62x + -40 = (4x + -5)(-6x + 8)
# 13. -12x^2 + 6x + 36 = (4x + 6)(-3x + 6)
# 14. 8x^2 + 6x + 1 = (4x + 1)(2x + 1)
# 15. 9x^2 + 39x + 30 = (3x + 10)(3x + 3)
# 16. -4x^2 + -43x + -30 = (4x + 3)(-1x + -10)
# 17. 4x^2 + 20x + 24 = (4x + 8)(1x + 3)
# 18. 5x^2 + -10x + -40 = (1x + -4)(5x + 10)
# 19. 6x^2 + -2x + -4 = (6x + 4)(1x + -1)
# 20. 15x^2 + 21x + -18 = (3x + 6)(5x + -3)
