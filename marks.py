print("Student Marks Calculator")

m1 = float(input("Enter marks of subject 1: "))
m2 = float(input("Enter marks of subject 2: "))
m3 = float(input("Enter marks of subject 3: "))

total = m1 + m2 + m3
percentage = total / 300 * 100

print("Total Marks:", total)
print("Percentage:", percentage)
if percentage >= 50:
    print("Result: Pass")
else:
    print("Result: Fail")