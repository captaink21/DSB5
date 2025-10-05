import timeit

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


if __name__ == '__main__':
    loop_time = timeit.timeit(get_gmails_loop, number=90_000_000)
    listcomp_time = timeit.timeit(get_gmails_listcomp, number=90_000_000)

    if listcomp_time <= loop_time:
        print("it is better to use a list comprehension")
    else:
        print("it is better to use a loop")

    times_sorted = sorted([loop_time, listcomp_time])
    print(f"{times_sorted[0]} vs {times_sorted[1]}")
