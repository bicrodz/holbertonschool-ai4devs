def average_grade(grades):
    """Return the average of a list of grades."""
    return sum(grades) / len(grades)


def report(students):
    """Print the average grade of every student."""
    for name, grades in students.items():
        print(f"{name}: {average_grade(grades):.1f}")


def main():
    students = {
        "Ana": [90, 85, 100],
        "Luis": [70, 65, 80],
        "Marta": [],
    }
    report(students)


if __name__ == "__main__":
    main()
