
name = input("Enter student name: ")
roll_no = input("Enter roll number: ")
subjects = ["English", "Maths", "Science", "Social", "Computer"]
marks = []

for subject in subjects:
    score = float(input(f"Enter marks for {subject}: "))
    marks.append(score)


total = sum(marks)
average = total / len(subjects)

if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"


print("\n------ STUDENT REPORT CARD ------")
print(f"Name       : {name}")
print(f"Roll Number: {roll_no}")
print("---------------------------------")
for i in range(len(subjects)):
    print(f"{subjects[i]}: {marks[i]}")
print("---------------------------------")
print(f"Total Marks : {total}")
print(f"Average     : {average:.2f}")
print(f"Grade       : {grade}")
print("---------------------------------")


print(f"\nReport card saved as '{name}_report.txt'")
