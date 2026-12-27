import io
from contextlib import redirect_stdout


def average_grade(grades):
    """Return the average of a list of grades, or None if there are none."""
    if not grades:
        return None
    return sum(grades) / len(grades)


def report(students):
    """Print the average grade of every student."""
    for name, grades in students.items():
        average = average_grade(grades)
        text = "N/A" if average is None else f"{average:.1f}"
        print(f"{name}: {text}")


def main():
    students = {
        "Ana": [90, 85, 100],
        "Luis": [70, 65, 80],
        "Marta": [],
    }
    report(students)

    assert average_grade([]) is None
    assert average_grade([100]) == 100
    assert round(average_grade([90, 85, 100]), 1) == 91.7
    output = io.StringIO()
    with redirect_stdout(output):
        report(students)
    assert output.getvalue().splitlines() == [
        "Ana: 91.7", "Luis: 71.7", "Marta: N/A"]
    print("All tests passed")


if __name__ == "__main__":
    main()
