from random import randint, choice
import matplotlib.pyplot as plt
import numpy as np

number = 20
if 1 < number < 5:
    pass


def drawLines():
    pass


def draw_lines(ax) -> tuple[list, list]:
    m = randint(-5, 5) / choice([1, randint(2, 5)])
    c = randint(-9, 9)
    modifier = randint(-5, 5)

    x1 = randint(-8, 8)
    x2 = randint(-8, 8)

    x = np.linspace(-100, 100, 100)

    ax.plot(x, m * x + c)
    print(m)
    ax.plot(x, (-1 / m) * x + c + modifier)

    y_returns = [m * x1 + c, m * x2 + c]  # , c + modifier]
    while (y_returns[0] % 1 != 0) or (y_returns[0] < -8) or (y_returns[0] > 8):
        x1 = randint(-8, 8)
        y_returns[0] = m * x1 + c
    while (y_returns[1] % 1 != 0) or (y_returns[1] < -8) or (y_returns[1] > 8):
        x2 = randint(-8, 8)
        y_returns[1] = m * x2 + c
    x_returns = [x1, x2]  # , 0]

    print(x_returns)
    print(y_returns)

    return x_returns, y_returns


def main():
    for i in range(0, 5):
        fig = plt.figure()
        ax = plt.axes()

        ax.set_xticks(np.arange(-15, 15, 1))
        ax.set_yticks(np.arange(-15, 15, 1))
        # plt.scatter(x, y)

        plt.xlim(-15, 15)
        plt.ylim(-15, 15)

        m = randint(-5, 5)
        c = randint(-9, 9)
        modifier = randint(-5, 5)

        x1 = randint(-8, 8)
        x2 = randint(-8, 8)

        coord1 = (x1, m * x1 + c)
        coord2 = (x2, m * x2 + c)

        x = np.linspace(-100, 100, 100)

        ax.plot(x, m * x + c)

        plt.show()

        pass
