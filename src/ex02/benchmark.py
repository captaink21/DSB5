#!/usr/bin/env python3
import timeit
import sys

emails = [
    'john@gmail.com', 'james@gmail.com', 'alice@yahoo.com',
    'anna@live.com', 'philipp@gmail.com'
] * 5

def get_gmails_loop():
    result = []
    for email in emails:
        if email.endswith('@gmail.com'):
            result.append(email)
    return result


def get_gmails_listcomp():
    return [email for email in emails if email.endswith('@gmail.com')]


def get_gmails_map():
    return [e for e in map(lambda email: email if email.endswith('@gmail.com') else None, emails) if e]

def is_gmail(email):
    return email.endswith('@gmail.com')

def get_gmails_filter():
    return list(filter(is_gmail, emails))


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("./benchmark.py loop 10000000")
        sys.exit(1)

    func_name = sys.argv[1]
    number = int(sys.argv[2])

    funcs = {
        "loop": get_gmails_loop,
        "list_comprehension": get_gmails_listcomp,
        "map": get_gmails_map,
        "filter": get_gmails_filter
    }

    if func_name not in funcs:
        print("Неизвестная функция, используй loop или list_comprehension или map или filter")
        sys.exit(1)

    t = timeit.timeit(funcs[func_name], number=number)
    print(t)
