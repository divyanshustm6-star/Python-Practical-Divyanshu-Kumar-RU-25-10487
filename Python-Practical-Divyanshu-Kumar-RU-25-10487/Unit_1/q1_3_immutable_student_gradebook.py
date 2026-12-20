"""
Name: Divyanshu Kumar
Roll Number: RU-25-10487
Unit: 1
Question Number: 1.3 - Immutable Student Gradebook Analytics
"""


def get_grade(percentage: float) -> str:
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"


def main() -> None:
    n = int(input("Enter number of students: "))
    records = []
    for i in range(n):
        print(f"\nStudent {i + 1}:")
        roll_no = input("  Roll No: ").strip()
        name = input("  Name: ").strip()
        m1 = float(input("  Marks in Subject 1: "))
        m2 = float(input("  Marks in Subject 2: "))
        m3 = float(input("  Marks in Subject 3: "))
        m4 = float(input("  Marks in Subject 4: "))
        records.append((roll_no, name, (m1, m2, m3, m4)))

    # Immutable nested tuple of tuples
    students = tuple(records)

    results = []
    subject_totals = [0.0, 0.0, 0.0, 0.0]
    passed_all_count = 0

    print("\n" + "=" * 72)
    print(f"{'Roll No':<12}{'Name':<20}{'Total':>8}{'Percent':>10}{'Grade':>8}")
    print("=" * 72)

    for roll_no, name, marks in students:
        m1, m2, m3, m4 = marks
        total = m1 + m2 + m3 + m4
        pct = total / 4.0
        grade = get_grade(pct)
        results.append((name, pct, total, grade))

        for idx, m in enumerate(marks):
            subject_totals[idx] += m
        if all(m >= 40 for m in marks):
            passed_all_count += 1

        print(f"{roll_no:<12}{name:<20}{total:>8.2f}{pct:>9.2f}%{grade:>8}")

    print("=" * 72)

    if students:
        topper = max(results, key=lambda x: x[1])
        lowest = min(results, key=lambda x: x[1])
        ranked_names = tuple(r[0] for r in sorted(results, key=lambda x: x[1], reverse=True))

        print(f"Class Topper              : {topper[0]} ({topper[1]:.2f}%)")
        print(f"Lowest Scorer             : {lowest[0]} ({lowest[1]:.2f}%)")
        print("Subject-wise Averages     : " + ", ".join(
            f"S{i + 1}: {t / len(students):.2f}" for i, t in enumerate(subject_totals)
        ))
        print(f"Students Passing All Subj : {passed_all_count}")
        print(f"Ranked Names Tuple        : {ranked_names}")


if __name__ == "__main__":
    main()
