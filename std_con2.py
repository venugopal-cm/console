records = {}

def get_grade(marks):
    if marks < 35:
        return "Fail", "Fail"
    elif marks >= 90:
        return "A", "Pass"
    elif marks >= 80:
        return "B", "Pass"
    elif marks >= 70:
        return "C", "Pass"
    else:
        return "Fail", "Fail"

def student_details():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    if roll in records:
        print("Record already exists for this roll number.\n")
        return

    phone = input("Enter phone number: ")
    email = input("Enter email ID: ")
    branch = input("Enter branch: ")
    section = input("Enter section: ")
    address = input("Enter address: ")

    try:
        java = float(input("Enter Java marks: "))
        dot_net = float(input("Enter .Net marks: "))
        web_dev = float(input("Enter Web Development marks: "))
        database = float(input("Enter Database marks: "))
        python = float(input("Enter Python marks: "))
    except ValueError:
        print(" Please enter valid numbers for marks.\n")
        return

    total = java + dot_net + web_dev + database + python
    average = total / 5

    grades_status = {
        "Java": get_grade(java),
        ".Net": get_grade(dot_net),
        "Web Development": get_grade(web_dev),
        "Database": get_grade(database),
        "Python": get_grade(python)
    }

    overall_status = "Pass"
    for _, (_, status) in grades_status.items():
        if status == "Fail":
            overall_status = "Fail"
            break

    record = {
        "Name": name,
        "Phone": phone,
        "Email": email,
        "Branch": branch,
        "Section": section,
        "Address": address,
        "Marks": {
            "Java": java,
            ".Net": dot_net,
            "Web Development": web_dev,
            "Database": database,
            "Python": python
        },
        "Grades": {subj: grade for subj, (grade, _) in grades_status.items()},
        "Total": total,
        "Average": average,
        "Status": overall_status
    }

    records[roll] = record
    print("\n Student record added successfully!\n")
    display_student(roll)

def display_student(roll):
    if roll not in records:
        print(" Roll number not found.\n")
        return

    record = records[roll]
    print("---- Student Report ----")
    print(f"Name: {record['Name']}")
    print(f"Roll Number: {roll}")
    print(f"Phone: {record['Phone']}")
    print(f"Email: {record['Email']}")
    print(f"Branch: {record['Branch']}")
    print(f"Section: {record['Section']}")
    print(f"Address: {record['Address']}\n")

    print("Marks & Grades:")
    for subject, mark in record["Marks"].items():
        grade = record["Grades"][subject]
        print(f"{subject}: {mark} -> Grade: {grade}")

    print(f"\nTotal Marks: {record['Total']}")
    print(f"Average Marks: {record['Average']:.2f}")
    print(f"Final Status: {record['Status']}")
    print("------------------------\n")

def remove_student(roll):
    if roll in records:
        del records[roll]
        print(f" Record with roll number {roll} removed.\n")
    else:
        print(" Roll number not found.\n")

# ---------- Main Menu ----------
while True:
    print("========= Student Record System =========")
    print("1. Add Student Record")
    print("2. View Student Record by Roll Number")
    print("3. Remove Student Record")
    print("4. Exit")
    print("=========================================")

    choice = input("Enter your choice: ")

    if choice == '1':
        student_details()
    elif choice == '2':
        roll = input("Enter Roll Number to search: ")
        display_student(roll)
    elif choice == '3':
        roll = input("Enter Roll Number to remove: ")
        remove_student(roll)
    elif choice == '4':
        print(" Exiting the program. Goodbye!")
        break
    else:
        print(" Invalid choice. Please try again.\n")
