def count_digits(n):
    count = 0

    while n > 0:
        n = n // 10
        count += 1

    print("Number of digits:", count)

count_digits(3127)