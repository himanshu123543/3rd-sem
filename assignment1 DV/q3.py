# Q3: Marks of 10 students using for loop
marks = []

for i in range(10):
    m = int(input("Enter marks of student " + str(i + 1) + ": "))
    marks.append(m)

print("Marks:", marks)
print("Highest marks:", max(marks))
print("Lowest marks:", min(marks))
print("Average marks:", sum(marks) / len(marks))

count = 0
for m in marks:
    if m > 75:
        count += 1
print("Students scoring above 75:", count)
