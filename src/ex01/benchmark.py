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

def get_gmails_map():
    return list(filter(None, map(lambda e: e if e.endswith('@gmail.com') else None, emails)))

if __name__ == '__main__':
    loop_time = timeit.timeit(get_gmails_loop, number=90_000_000)
    listcomp_time = timeit.timeit(get_gmails_listcomp, number=90_000_000)
    map_time = timeit.timeit(get_gmails_map, number=90_000_000)

    best_time = min(loop_time, listcomp_time, map_time)
    if best_time == map_time:
        print("it is better to use a map")
    elif best_time == listcomp_time:
        print("it is better to use a list comprehension")
    else:
        print("it is better to use a loop")


    times_sorted = sorted([loop_time, listcomp_time, map_time])
    print(f"{times_sorted[0]} vs {times_sorted[1]} vs {times_sorted[2]}")
