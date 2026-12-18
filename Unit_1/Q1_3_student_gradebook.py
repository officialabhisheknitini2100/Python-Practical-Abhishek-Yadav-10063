# Name: Abhishek Yadav
# Roll Number: 10063
# Unit: 1
# Question Number: 1.3
# Immutable Student Gradebook Analytics

def get_grade(percentage):
    if percentage >= 90:
        return "A"
    if percentage >= 75:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 40:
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
        roll_no = input("Roll number: ").strip()
        name = input("Name: ").strip()
        marks = tuple(float(input(f"Marks in subject {j + 1} (out of 100): ")) for j in range(4))
        if any(mark < 0 or mark > 100 for mark in marks):
            print("Marks must be between 0 and 100. Please enter this student again.")
            return
        students.append((roll_no, name, marks))

    # Convert the collection into an immutable nested tuple.
    students = tuple(students)
    results = []
    subject_totals = [0.0] * 4
    pass_all_count = 0

    print("\nSTUDENT GRADEBOOK")
    for roll_no, name, marks in students:  # tuple unpacking
        total = sum(marks)
        percentage = total / 4
        grade = get_grade(percentage)
        results.append((name, total, percentage, grade))
        for index, mark in enumerate(marks):
            subject_totals[index] += mark
        if all(mark >= 40 for mark in marks):
            pass_all_count += 1
        print(f"{roll_no:<12} {name:<20} Total={total:6.1f}/400  "
              f"Percentage={percentage:5.2f}%  Grade={grade}")

    topper = max(results, key=lambda item: item[2])
    lowest = min(results, key=lambda item: item[2])
    averages = tuple(total / n for total in subject_totals)
    ranking = tuple(item[0] for item in sorted(results, key=lambda item: item[2], reverse=True))

    print("\nClass topper:", topper[0], f"({topper[2]:.2f}%)")
    print("Lowest scorer:", lowest[0], f"({lowest[2]:.2f}%)")
    print("Subject-wise averages:", tuple(round(x, 2) for x in averages))
    print("Students passing all subjects:", pass_all_count)
    print("Ranked tuple of student names:", ranking)

if __name__ == "__main__":
    main()
