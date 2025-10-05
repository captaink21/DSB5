import timeit
import sys
from functools import reduce

def sum_squares_loop(n):
    total = 0
    for i in range(1, n + 1):
        total += i * i
    return total

def sum_squares_reduce(n):
    return reduce(lambda acc, x: acc + x * x, range(1, n + 1))

if __name__ == '__main__':
    if len(sys.argv) != 4:
        print("./benchmark.py loop 10000000 5")
        sys.exit()

    func_name = sys.argv[1]
    number = int(sys.argv[2])
    n = int(sys.argv[3])

    funcs = {
        "loop": lambda: sum_squares_loop(n),
        "reduce": lambda: sum_squares_reduce(n)
    }

    if func_name not in funcs:
        print("Используй 1 аргументом loop или reduce")
        sys.exit()

    t = timeit.timeit(funcs[func_name], number=number)
    print(t)
