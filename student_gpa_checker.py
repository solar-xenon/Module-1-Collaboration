# Name: Zac Collins
# File Name: student_gpa_checker.py
# Description: This app accepts student names and GPAs, then checks if they qualify for the Dean's List or Honor Roll.
#              The program continues to process student records until 'ZZZ' is entered as the last name.

def check_student_gpa():
    while True:
        last_name = input("Enter student's last name (or 'ZZZ' to quit): ").strip()
        if last_name.upper() == 'ZZZ':
            print("Exiting GPA checker. Goodbye!")
            break

        first_name = input("Enter student's first name: ").strip()
        
        try:
            gpa = float(input("Enter student's GPA: "))
        except ValueError:
            print("Invalid GPA. Please enter a numeric value.")
            continue

        print(f"\nStudent: {first_name} {last_name}")
        if gpa >= 3.5:
            print("Congratulations! You've made the Dean's List.")
        elif gpa >= 3.25:
            print("Great job! You've made the Honor Roll.")
        else:
            print("Keep working hard! You're on your way.\n")

# Run the app
check_student_gpa()