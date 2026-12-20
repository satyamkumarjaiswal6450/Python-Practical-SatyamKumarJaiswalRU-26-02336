# Name: Satyam Kumar Jaiswal
# Roll Number: RU-26-02336
# Unit: 5 | Question: 5.2
# Topic: Multi-Chart Student Performance Report

import random
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def assign_grade(percentage):
    if percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"

def main():
    random.seed(23)
    subjects = ["Python", "Java", "Maths", "AI", "Statistics"]
    records = []
    for number in range(1, 26):
        row = {"Name": f"Student_{number:02d}"}
        for subject in subjects:
            row[subject] = random.randint(35, 100)
        records.append(row)

    df = pd.DataFrame(records)
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)
    df["Grade"] = df["Percentage"].apply(assign_grade)

    print("Student performance report:")
    print(df.to_string(index=False))
    averages = df[subjects].mean()
    print("\nSubject-wise averages:")
    print(averages)

    # Chart 1: Bar chart with value labels, title, legend and grid.
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(subjects, averages, label="Average marks")
    ax.set_title("Average Marks per Subject")
    ax.set_xlabel("Subjects")
    ax.set_ylabel("Average Marks")
    ax.grid(axis="y", alpha=0.3)
    ax.legend()
    ax.bar_label(bars, fmt="%.1f")
    fig.tight_layout()
    fig.savefig(BASE_DIR / "subject_average.png", dpi=300)
    plt.show()

    # Chart 2: Grade distribution pie chart with the largest slice exploded.
    grade_counts = df["Grade"].value_counts().sort_index()
    largest_grade = grade_counts.idxmax()
    explode = [0.1 if grade == largest_grade else 0 for grade in grade_counts.index]
    fig, ax = plt.subplots(figsize=(7, 6))
    ax.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
           explode=explode, startangle=90)
    ax.set_title("Grade Distribution")
    ax.legend(title="Grades")
    fig.tight_layout()
    fig.savefig(BASE_DIR / "grade_distribution.png", dpi=300)
    plt.show()

    # Chart 3: Histogram of overall percentages.
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
    ax.set_title("Distribution of Overall Percentages")
    ax.set_xlabel("Percentage")
    ax.set_ylabel("Number of Students")
    ax.grid(axis="y", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(BASE_DIR / "percentage_histogram.png", dpi=300)
    plt.show()

    df.to_csv(BASE_DIR / "student_performance.csv", index=False)
    print("\nSaved subject_average.png, grade_distribution.png, percentage_histogram.png")
    print("Saved student_performance.csv")

if __name__ == "__main__":
    main()
