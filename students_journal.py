# This program asks for students' grades and saves them in a journal.
# Enter 0 to finish the grades of one student.
# Enter "stop" instead of a name to finish the program.
journal = {}
name = input("Name of a student ")
while name != "stop":
    grade = int(input("Enter a grade (0 to finish): "))
    while grade != 0:
        if grade < 1 or grade > 5:
            print("Wrong grade")
        else:
            if name not in journal:
                journal[name] = []
            journal[name].append(grade)
        grade = int(input("Enter a grade (0 to finish): "))
    name = input("Name of a student ")
for student, grades in journal.items():
    print(f"{student}: {grades}")
    
