# planner.py

days = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

def allocate_hours(total_hours, difficulties):

    schedule = {}

    total_difficulty = sum(
        difficulties.values()
    )

    if total_difficulty == 0:
        return schedule

    for course, difficulty in difficulties.items():

        course_hours = (
            difficulty / total_difficulty
        ) * total_hours

        schedule[course] = round(
            course_hours,
            2
        )

    return schedule

def display_schedule(schedule):

    print("\nStudy Plan")

    for course, hours in schedule.items():

        print(
            f"{course} - {hours} hours"
        )


def recursive_sum(hours_list):

    if len(hours_list) == 0:
        return 0

    return (
        hours_list[0] +
        recursive_sum(hours_list[1:])
    )