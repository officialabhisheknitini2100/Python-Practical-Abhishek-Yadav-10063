# Name: Abhishek Yadav
# Roll Number: 10063
# Unit: 5
# Question Number: 5.2
# Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

def grade(percentage):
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
    subjects = ["Python", "Maths", "English", "Physics", "Computer"]
    rows = [
        [85, 78, 90, 82, 88], [72, 68, 75, 70, 80],
        [92, 95, 88, 91, 96], [60, 65, 70, 58, 62],
        [45, 52, 48, 55, 50], [88, 84, 86, 90, 89],
        [76, 80, 78, 74, 82], [95, 92, 94, 96, 93],
        [55, 58, 62, 60, 57], [81, 79, 85, 83, 80],
        [67, 72, 69, 65, 70], [90, 88, 92, 89, 94],
        [38, 42, 35, 40, 45], [73, 75, 78, 72, 76],
        [86, 89, 84, 87, 90], [63, 60, 66, 68, 64],
        [98, 96, 97, 94, 99], [50, 54, 52, 48, 56],
        [79, 82, 80, 77, 84], [69, 66, 72, 70, 68],
    ]
    df = pd.DataFrame(rows, columns=subjects)
    df.insert(0, "Student_ID", [f"S{i:03d}" for i in range(1, 21)])
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)
    df["Grade"] = df["Percentage"].apply(grade)

    print("STUDENT PERFORMANCE DATA")
    print(df.to_string(index=False))
    averages = df[subjects].mean()
    print("\nSubject averages:\n", averages.round(2))
    print("\nGrade distribution:\n", df["Grade"].value_counts())

    # (a) Grouped/colored bar chart of average marks per subject.
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(averages.index, averages.values, label="Average marks")
    ax.bar_label(bars, fmt="%.1f", padding=3)
    ax.set_title("Average Marks per Subject")
    ax.set_ylabel("Average marks")
    ax.set_ylim(0, 110)
    ax.grid(axis="y", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig("subject_average_bar.png", dpi=300)
    plt.close(fig)

    # (b) Pie chart with the largest grade category exploded.
    grade_counts = df["Grade"].value_counts().sort_index()
    largest_index = grade_counts.values.argmax()
    explode = [0.12 if i == largest_index else 0 for i in range(len(grade_counts))]
    fig, ax = plt.subplots(figsize=(7, 6))
    ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
           explode=explode, startangle=90)
    ax.set_title("Grade Distribution")
    ax.legend(grade_counts.index, title="Grades", loc="best")
    fig.tight_layout()
    fig.savefig("grade_distribution_pie.png", dpi=300)
    plt.close(fig)

    # (c) Histogram of overall percentages.
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
    ax.set_title("Distribution of Overall Percentages")
    ax.set_xlabel("Percentage")
    ax.set_ylabel("Number of students")
    ax.grid(axis="y", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig("percentage_histogram.png", dpi=300)
    plt.close(fig)

    df.to_csv("student_performance.csv", index=False)
    print("\nSaved student_performance.csv and three PNG charts.")

if __name__ == "__main__":
    main()
