def sum_digits(n):
    total = 0

    while n > 0:
        digits = n%10
        total += digits
        
        n = n // 10
        

    print("sum of digits:", total)

sum_digits(312)