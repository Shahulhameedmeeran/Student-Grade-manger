"""Student Grade Manager CLI application."""

from typing import Dict, List, Tuple


def get_grade(mark: float) -> str:
    """Return letter grade (A-E) for a valid mark between 0 and 100."""
    if not isinstance(mark, (int, float)) or isinstance(mark, bool):
        raise TypeError("Mark must be a numeric value.")
    if mark < 0 or mark > 100:
        raise ValueError("Mark must be between 0 and 100.")

    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "E"


def parse_student_count(raw_count: str) -> int:
    """Validate and parse the number of students (n >= 1)."""
    if raw_count is None:
        raise ValueError("Student count cannot be empty.")
    cleaned = raw_count.strip()
    if not cleaned:
        raise ValueError("Student count cannot be empty.")
    try:
        count = int(cleaned)
    except ValueError as exc:
        raise ValueError("Student count must be a whole number.") from exc

    if count <= 0:
        raise ValueError("Student count must be greater than 0.")
    return count


def validate_student_name(raw_name: str, existing_students: Dict[str, float]) -> str:
    """Validate non-empty name and reject duplicates (case-insensitive)."""
    if raw_name is None:
        raise ValueError("Student name cannot be empty.")
    name = raw_name.strip()
    if not name:
        raise ValueError("Student name cannot be empty.")

    normalized_existing = {k.strip().lower() for k in existing_students}
    if name.lower() in normalized_existing:
        raise ValueError(f"Duplicate student name '{name}' is not allowed.")
    return name


def parse_student_mark(raw_mark: str) -> float:
    """Validate and parse a mark in the range [0, 100]."""
    if raw_mark is None:
        raise ValueError("Mark cannot be empty.")
    cleaned = raw_mark.strip()
    if not cleaned:
        raise ValueError("Mark cannot be empty.")

    try:
        mark = float(cleaned)
    except ValueError as exc:
        raise ValueError("Mark must be a valid number.") from exc

    if mark < 0 or mark > 100:
        raise ValueError("Mark must be between 0 and 100.")

    # Normalize whole numbers like 92.0 -> 92 for clean display
    return int(mark) if mark.is_integer() else mark


def calculate_summary(students: Dict[str, float]) -> Tuple[float, float, float]:
    """Calculate (average, highest, lowest) marks for non-empty student data."""
    if not students:
        raise ValueError("No student records available to calculate summary.")

    marks = list(students.values())
    average = round(sum(marks) / len(marks), 1)
    highest = max(marks)
    lowest = min(marks)

    highest = int(highest) if isinstance(highest, float) and highest.is_integer() else highest
    lowest = int(lowest) if isinstance(lowest, float) and lowest.is_integer() else lowest
    return average, highest, lowest


def format_report(students: Dict[str, float]) -> str:
    """Format the student table and summary block matching the assignment layout."""
    if not students:
        return "No student records to display."

    rows: List[Tuple[str, str, str]] = []
    for name, mark in students.items():
        grade = get_grade(mark)
        mark_str = f"{int(mark)}" if isinstance(mark, float) and mark.is_integer() else f"{mark}"
        rows.append((name, mark_str, grade))

    name_width = max(len("Name"), *(len(r[0]) for r in rows)) + 2
    mark_width = max(len("Mark"), *(len(r[1]) for r in rows)) + 2
    grade_width = max(len("Grade"), *(len(r[2]) for r in rows)) + 2

    lines = [
        f"{'Name':<{name_width}}{'Mark':<{mark_width}}{'Grade':<{grade_width}}",
    ]
    for name, mark_str, grade in rows:
        lines.append(f"{name:<{name_width}}{mark_str:<{mark_width}}{grade:<{grade_width}}")

    average, highest, lowest = calculate_summary(students)
    lines.append(f"Average: {average:.1f}")
    lines.append(f"Highest: {highest} Lowest: {lowest}")
    return "\n".join(lines)


def prompt_student_count() -> int:
    """Module 1: Prompt user until a valid positive integer count is entered."""
    while True:
        raw = input("Enter number of students: ")
        try:
            return parse_student_count(raw)
        except ValueError as err:
            print(f"Invalid input: {err} Please try again.")


def collect_students(count: int) -> Dict[str, float]:
    """Module 2: Collect unique student names and valid marks for `count` students."""
    students: Dict[str, float] = {}
    for idx in range(1, count + 1):
        while True:
            raw_name = input(f"Enter name for student {idx}: ")
            try:
                name = validate_student_name(raw_name, students)
                break
            except ValueError as err:
                print(f"Invalid name: {err} Please enter a different name.")

        while True:
            raw_mark = input(f"Enter mark for {name} (0-100): ")
            try:
                mark = parse_student_mark(raw_mark)
                break
            except ValueError as err:
                print(f"Invalid mark: {err} Please enter a value between 0 and 100.")

        students[name] = mark
    return students


def run_grade_manager() -> None:
    """Orchestrate Module 1, Module 2, and Module 3."""
    count = prompt_student_count()
    students = collect_students(count)
    print()
    print(format_report(students))


if __name__ == "__main__":
    run_grade_manager()