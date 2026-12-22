# Q2: Salary calculation
basic = float(input("Enter basic salary: "))

hra = 0.20 * basic
da = 0.10 * basic
gross = basic + hra + da

print("HRA =", hra)
print("DA =", da)
print("Gross Salary =", gross)

if gross < 25000:
    print("Salary Category: Low")
elif gross <= 50000:
    print("Salary Category: Medium")
else:
    print("Salary Category: High")
