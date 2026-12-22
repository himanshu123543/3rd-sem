# Q1: Student marks, total, average, percentage, grade
name = "Aarav Sharma"      # string
roll_no = 2201             # integer
m1 = 78                    # integer
m2 = 85
m3 = 69

total = m1 + m2 + m3
average = total / 3
percentage = (total / 300) * 100

print("Name:", name)
print("Roll No:", roll_no)
print("Total:", total)
print("Average:", round(average, 2))
print("Percentage:", round(percentage, 2), "%")

if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "F (Fail)"
print("Grade:", grade)
