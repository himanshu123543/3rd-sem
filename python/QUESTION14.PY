num = float(input("Enter a decimal number: "))

integer_part = int(num)
fractional_part = int((num - integer_part) * 100)

print("Integer part =", integer_part)
print("Fractional part =", fractional_part)