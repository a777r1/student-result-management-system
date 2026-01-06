class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks
    def calculate_grade(self):
        total = sum(self.marks)

        if total >= 250:
            return total, "A"
        elif total >= 200:
            return total, "B"
        elif total >= 150:
            return total, "C"
        else:
            return total, "Fail"
name = input("Enter student name: ")
roll = input("Enter roll number: ")

marks = []
for i in range(5):
    m = int(input(f"Enter marks for subject {i+1}: "))
    marks.append(m)
student = Student(name, roll, marks)
total, grade = student.calculate_grade()
print("\n--- RESULT ---")
print("Name:", student.name)
print("Roll:", student.roll)
print("Total Marks:", total)
print("Grade:", grade)
with open("results.txt", "a") as file:
    file.write(f"{student.name}, {student.roll}, {total}, {grade}\n")
