# main.py

from student_profile import *
from planner import *
from directory import *

def get_valid_float(prompt, min_val=0):

    while True:
        try:
            value = float(input(prompt))
            if value < min_val:
                print(f"Please enter a value >= {min_val}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")

def get_valid_int(prompt, min_val=0):
    while True:
        try:
            value = int(input(prompt))
            if value < min_val:
                print(f"Please enter a value >= {min_val}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")

student_name = input("Enter student name: ")

major = input("Enter major: ")

student = StudentProfile(
    student_name,
    major
)

directory = load_directory(
    "campus_data.txt"
)

choice = ""

while choice != "5":
    print("\n===== BUFF BRAIN =====")
    print("1. Course & Grade Manager")
    print("2. Study Planner")
    print("3. Campus Directory")
    print("4. Show Student Profile")
    print("5. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        course_name = input(
            "Course name: "
        )
        credit_hours = get_valid_int(
            "Credit hours: ",
            1
        )
        student.add_course(
            course_name,
            credit_hours
        )
        more = "y"
        while more.lower() == "y":
            label = input(
                "Assignment name: "
            )
            score = get_valid_float(
                "Score: ",
                0
            )
            weight = get_valid_float(
                "Weight: ",
                0
            )
            student.add_grade_item(
                course_name,
                label,
                score,
                weight
            )
            more = input(
                "Add another assignment? (y/n): "
            )
        print(
            "\nCourse information saved."
        )
        student.display_course_summary(
            course_name
        )

    elif choice == "2":
        if not student.courses:
            print(
                "Please add at least one course first."
            )

        else:
            days = [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday",
                "Saturday",
                "Sunday"
            ]

            daily_hours = {}
            for day in days:
                daily_hours[day] = get_valid_float(
                    f"Study hours available for {day}: ",
                    0
                )

            difficulties = {}
            for course in student.courses:
                difficulty = get_valid_int(
                    f"Difficulty for {course} (1-5): ",
                    1
                )
                while difficulty > 5:
                    print(
                        "Difficulty must be between 1 and 5."
                    )
                    difficulty = get_valid_int(
                        f"Difficulty for {course} (1-5): ",
                        1
                    )
                difficulties[course] = difficulty
            print(
                "\n===== WEEKLY STUDY PLAN ====="
            )

            total_week_hours = []
            for day in days:
                print(f"\n{day}")
                schedule = allocate_hours(
                    daily_hours[day],
                    difficulties
                )
                display_schedule(
                    schedule
                )
                day_total = recursive_sum(
                    list(schedule.values())
                )
                print(
                    f"Total Hours: {day_total}"
                )
                total_week_hours.append(
                    day_total
                )
            print(
                "\nTotal Weekly Study Hours:",
                recursive_sum(
                    total_week_hours
                )
            )

    elif choice == "3":
        print("\n1. Search by Name")
        print("2. List Department")
        print("3. List Building")
        option = input("Select: ")
        if option == "1":
            name = input("Name: ")
            result = search_by_name(
                directory,
                name
            )
            if result:
                print(
                    "\nRecord Found:"
                )
                print(
                    format_person(
                        result
                    )
                )
                save_search_log(
                    "Searched for " + name
                )
            else:
                print("Not found.")

        elif option == "2":
            dept = input(
                "Department: "
            )
            results = list_department(
                directory,
                dept
            )
            if len(results) == 0:
                print(
                    "No matching records found."
                )
            else:
                print(
                    "\nDepartment Results:"
                )
                for person in results:
                    print(
                        format_person(
                            person
                        )
                    )

        elif option == "3":
            building = input(
                "Building: "
            )
            results = list_building(
                directory,
                building
            )
            if len(results) == 0:
                print(
                    "No matching records found."
                )
            else:
                print(
                    "\nBuilding Results:"
                )
                for person in results:
                    print(
                        format_person(
                            person
                        )
                    )
        else:
            print(
                "Invalid selection."
            )

    elif choice == "4":
        print(student)

    elif choice == "5":
        print(
            "\nThank you for using Buff Brain!"
        )

    else:
        print(
            "Invalid choice. Please try again."
        )