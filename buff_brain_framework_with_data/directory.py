# directory.py

def load_directory(filename):

    directory = []

    try:

        with open(filename, "r") as file:

            for line in file:

                parts = [
                    item.strip()
                    for item in line.strip().split(",")
                ]

                if len(parts) == 4:
                    directory.append(parts)

    except FileNotFoundError:

        print("Directory file not found.")

    return directory

def search_by_name(directory, name):

    search_term = name.strip().lower()

    for person in directory:

        if search_term in person[0].lower():
            return person

    return None


def list_department(directory, department):

    results = []

    department = department.strip().lower()

    for person in directory:

        if person[2].lower() == department:
            results.append(person)

    return results


def list_building(directory, building):

    results = []

    building = building.strip().lower()

    for person in directory:

        if person[3].lower() == building:
            results.append(person)

    return results


def format_person(person):

    return (
        f"Name: {person[0]} | "
        f"Role: {person[1]} | "
        f"Department: {person[2]} | "
        f"Building: {person[3]}"
    )


def save_search_log(text):

    with open("activity_log.txt", "a") as file:
        file.write(text + "\n")