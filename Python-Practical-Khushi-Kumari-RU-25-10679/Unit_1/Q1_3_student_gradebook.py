# Name: Khushi Kumari
# Roll Number: RU-25-10679
# Unit: 1
# Question Number: 1.3
# Immutable Student Gradebook Analytics

def get_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"

def main():
    students = []
    n = int(input("Enter number of students: "))
    if n <= 0:
        print("Number of students must be positive.")
        return

    for i in range(n):
        print(f"\nStudent {i + 1}")
        roll_no = input("Roll number: ")
        name = input("Name: ")
        marks = tuple(float(input(f"Marks in subject {j + 1}: ")) for j in range(4))
        students.append((roll_no, name, marks))

    # Convert to a nested tuple to keep the stored gradebook immutable.
    gradebook = tuple(students)
    results = []
    subject_totals = [0.0] * 4
    passing_all = 0

    print("\nSTUDENT RESULT")
    for roll_no, name, marks in gradebook:
        total = sum(marks)
        percentage = total / 4
        grade = get_grade(percentage)
        results.append((name, total, percentage, grade))
        for index, mark in enumerate(marks):
            subject_totals[index] += mark
        if all(mark >= 40 for mark in marks):
            passing_all += 1
        print(f"{roll_no:<12} {name:<20} Total: {total:.1f}/400  "
              f"Percentage: {percentage:.2f}%  Grade: {grade}")

    topper = max(results, key=lambda item: item[2])
    lowest = min(results, key=lambda item: item[2])
    averages = tuple(total / n for total in subject_totals)
    ranking = tuple(item[0] for item in sorted(results, key=lambda item: item[2], reverse=True))

    print("\nClass topper:", topper[0], f"({topper[2]:.2f}%)")
    print("Lowest scorer:", lowest[0], f"({lowest[2]:.2f}%)")
    print("Subject-wise averages:", tuple(round(x, 2) for x in averages))
    print("Students passing all subjects:", passing_all)
    print("Ranked student names:", ranking)

if __name__ == "__main__":
    main()
