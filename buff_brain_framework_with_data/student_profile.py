# student_profile.py

def calculate_course_average(items):

    total = 0
    total_weight = 0

    for item in items:

        total += (
            item["score"] *
            item["weight"]
        )

        total_weight += (
            item["weight"]
        )

    if total_weight == 0:
        return 0

    return total / total_weight


def get_letter_grade(avg):

    if avg >= 90:
        return "A"

    elif avg >= 80:
        return "B"

    elif avg >= 70:
        return "C"

    elif avg >= 60:
        return "D"

    else:
        return "F"


class StudentProfile:

    def __init__(self, name, major):

        self.name = name
        self.major = major
        self.courses = {}

    def add_course(
        self,
        course_name,
        credit_hours
    ):

        if course_name not in self.courses:

            self.courses[course_name] = {
                "credits": credit_hours,
                "items": []
            }

    def add_grade_item(
        self,
        course,
        label,
        score,
        weight
    ):

        if course in self.courses:

            self.courses[course]["items"].append(
                {
                    "label": label,
                    "score": score,
                    "weight": weight
                }
            )

    def display_course_summary(
        self,
        course_name
    ):

        if course_name not in self.courses:

            print(
                "Course not found."
            )

            return

        items = self.courses[
            course_name
        ]["items"]

        avg = calculate_course_average(
            items
        )

        print(
            "\n----- COURSE SUMMARY -----"
        )

        print(
            f"Course: {course_name}"
        )

        print(
            f"Average: {avg:.2f}"
        )

        print(
            "Letter Grade:",
            get_letter_grade(avg)
        )

    def compute_overall_gpa(self):

        total_points = 0
        total_credits = 0

        for course, data in (
            self.courses.items()
        ):

            if not data["items"]:
                continue

            avg = calculate_course_average(
                data["items"]
            )

            if avg >= 90:
                gpa = 4.0

            elif avg >= 80:
                gpa = 3.0

            elif avg >= 70:
                gpa = 2.0

            elif avg >= 60:
                gpa = 1.0

            else:
                gpa = 0.0

            total_points += (
                gpa *
                data["credits"]
            )

            total_credits += (
                data["credits"]
            )

        if total_credits == 0:
            return 0

        return round(
            total_points /
            total_credits,
            2
        )

    def __str__(self):

        result = (
            "\n----- STUDENT PROFILE -----\n"
        )

        result += (
            f"Name: {self.name}\n"
        )

        result += (
            f"Major: {self.major}\n\n"
        )

        for course, data in (
            self.courses.items()
        ):

            result += (
                f"Course: {course}\n"
            )

            if not data["items"]:

                result += (
                    "No grades yet\n\n"
                )

                continue

            avg = calculate_course_average(
                data["items"]
            )

            result += (
                f"Average: {avg:.2f}\n"
            )

            result += (
                f"Letter Grade: "
                f"{get_letter_grade(avg)}\n\n"
            )

        result += (
            f"Overall GPA: "
            f"{self.compute_overall_gpa()}\n"
        )

        return result