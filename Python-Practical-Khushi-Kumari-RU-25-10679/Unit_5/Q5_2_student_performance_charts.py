# Name: Khushi Kumari
# Roll Number: RU-25-10679
# Unit: 5
# Question Number: 5.2
# Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

FOLDER = Path(__file__).parent

def grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    return "F"

def main():
    # Twenty student records across five subjects.
    data = {
        "Name": [f"Student_{i:02d}" for i in range(1, 21)],
        "Python": [88, 76, 91, 67, 82, 73, 95, 61, 78, 84, 69, 90, 72, 86, 80, 65, 93, 77, 83, 71],
        "Maths":  [79, 82, 94, 70, 75, 68, 89, 63, 81, 87, 72, 92, 74, 85, 78, 66, 96, 80, 84, 73],
        "English":[85, 74, 88, 79, 91, 70, 83, 65, 76, 89, 72, 94, 78, 82, 86, 69, 90, 75, 81, 77],
        "DBMS":   [92, 80, 87, 72, 84, 76, 96, 68, 79, 85, 71, 91, 75, 88, 82, 67, 94, 78, 86, 73],
        "OS":     [81, 77, 90, 65, 88, 74, 92, 62, 83, 86, 70, 95, 76, 84, 79, 64, 91, 75, 87, 72]
    }
    df = pd.DataFrame(data)
    subjects = ["Python", "Maths", "English", "DBMS", "OS"]
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)
    df["Grade"] = df["Percentage"].apply(grade)

    averages = df[subjects].mean()
    grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
    print("SUBJECT AVERAGES")
    print(averages.round(2))
    print("\nSTUDENT RESULTS")
    print(df[["Name", "Total", "Percentage", "Grade"]].to_string(index=False))
    print("\nGRADE DISTRIBUTION")
    print(grade_counts)

    # Chart 1: subject average bar chart with value labels.
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(subjects, averages, label="Average marks")
    ax.bar_label(bars, fmt="%.1f")
    ax.set_title("Average Marks by Subject")
    ax.set_ylabel("Average marks")
    ax.set_ylim(0, 100)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(FOLDER / "subject_averages.png", dpi=300)
    plt.close(fig)

    # Chart 2: grade distribution pie chart with the largest slice exploded.
    fig, ax = plt.subplots(figsize=(7, 6))
    explode = [0.12 if value == grade_counts.max() and value > 0 else 0 for value in grade_counts]
    ax.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
           explode=explode, startangle=90)
    ax.set_title("Student Grade Distribution")
    ax.legend(grade_counts.index, title="Grades", loc="best")
    fig.tight_layout()
    fig.savefig(FOLDER / "grade_distribution.png", dpi=300)
    plt.close(fig)

    # Chart 3: histogram of overall percentages.
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["Percentage"], bins=7, edgecolor="black", label="Students")
    ax.set_title("Distribution of Overall Percentages")
    ax.set_xlabel("Percentage")
    ax.set_ylabel("Number of students")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(FOLDER / "percentage_histogram.png", dpi=300)
    plt.close(fig)

    print("\nSaved subject_averages.png, grade_distribution.png, and percentage_histogram.png.")

if __name__ == "__main__":
    main()
