def print_even(a, b):
    start = min(a, b)
    end = max(a, b)

    for i in range(start, end + 1):
        if i % 2 == 0:
            print_even(3,10)