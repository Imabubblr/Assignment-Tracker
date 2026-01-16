# main.py
from storage import load_data, save_data
from models import Assignment, Exam

def add_assignment(assignments, course, name, due_date, priority, status):
    assignment = Assignment(course, name, due_date, priority, status)
    assignments.append(assignment)

def add_exam(exams, course, date, topics):
    exam = Exam(course, date, topics)
    exams.append(exam)

def show_menu():
    print("\n--- Assignment Tracker ---")
    print("1. Add assignment")
    print("2. Add exam")
    print("3. View assignments")
    print("4. View exams")
    print("5. Save and exit")

def menu_loop(assignments, exams):
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            course = input("Course name: ")
            name = input("Assignment name: ")
            due_date = input("Due date (YYYY-MM-DD): ")
            priority = input("Priority (High/Medium/Low): ")
            status = "Not started"

            add_assignment(assignments, course, name, due_date, priority, status)
            print("Assignment added!")

        elif choice == "2":
            course = input("Course name: ")
            date = input("Exam date (YYYY-MM-DD): ")
            topics = input("Topics / info: ")

            add_exam(exams, course, date, topics)
            print("Exam added!")

        elif choice == "3":
            print("\nAssignments:")
            if not assignments:
                print("No assignments.")
            for i, a in enumerate(assignments, start=1):
                print(f"{i}. {a.course} - {a.name} (Due: {a.due_date}, {a.priority})")

        elif choice == "4":
            print("\nExams:")
            if not exams:
                print("No exams.")
            for i, e in enumerate(exams, start=1):
                print(f"{i}. {e.course} exam on {e.date}")

        elif choice == "5":
            print("Saving and exiting...")
            break

        else:
            print("Invalid choice. Try again.")

def main():
    assignments, exams = load_data()
    menu_loop(assignments, exams)
    save_data(assignments, exams)


if __name__ == "__main__":
    main()
