# Name: Kunal Kumar | Roll No: RU-25-10725 | Unit: 5 | Question: 5.2
"""Student performance analysis with bar, pie, and histogram charts."""

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

def main():
    output_dir = Path(__file__).resolve().parent
    names = [f"Student_{i:02d}" for i in range(1,21)]
    data = {
        "Name": names,
        "Python": [78,88,65,92,56,73,81,69,95,62,84,77,58,90,71,67,86,74,80,93],
        "Statistics": [72,91,68,87,60,75,79,71,89,64,82,78,55,94,73,69,85,76,83,90],
        "Mathematics": [80,85,62,90,58,70,83,66,92,61,88,74,57,91,72,65,84,79,81,95],
        "DBMS": [75,89,70,86,63,78,82,68,94,66,85,76,59,92,74,71,87,80,84,90],
        "Communication": [82,87,71,89,65,76,85,72,93,68,86,79,61,90,77,73,88,81,83,92],
    }
    df = pd.DataFrame(data)
    subjects = list(data.keys())[1:]
    df["Total"] = df[subjects].sum(axis=1)
    df["Percentage"] = df["Total"] / len(subjects)
    df["Grade"] = pd.cut(df["Percentage"], bins=[-1,40,60,75,90,101],
                         labels=["F","D","C","B","A"], right=False)
    averages = df[subjects].mean()
    print("Subject averages:\n", averages)
    print("\nGrade counts:\n", df["Grade"].value_counts().sort_index())
    print("\nStudent results:\n", df[["Name","Total","Percentage","Grade"]].to_string(index=False))

    plt.figure(figsize=(9,5))
    bars = plt.bar(averages.index, averages.values, label="Average marks")
    plt.bar_label(bars, fmt="%.1f")
    plt.title("Average Marks by Subject"); plt.ylabel("Average marks")
    plt.grid(axis="y", alpha=.3); plt.legend(); plt.tight_layout()
    plt.savefig(output_dir / "subject_averages.png", dpi=300); plt.close()

    counts = df["Grade"].value_counts().reindex(["F","D","C","B","A"], fill_value=0)
    plt.figure(figsize=(7,6))
    plt.pie(counts.values, labels=counts.index, autopct="%1.1f%%",
            explode=[0,0,0,0,0.12], startangle=90)
    plt.title("Grade Distribution"); plt.legend(counts.index, title="Grades")
    plt.tight_layout(); plt.savefig(output_dir / "grade_distribution.png", dpi=300); plt.close()

    plt.figure(figsize=(8,5))
    plt.hist(df["Percentage"], bins=7, edgecolor="black", label="Students")
    plt.title("Distribution of Overall Percentages"); plt.xlabel("Percentage")
    plt.ylabel("Number of students"); plt.grid(axis="y", alpha=.3)
    plt.legend(); plt.tight_layout(); plt.savefig(output_dir / "percentage_histogram.png", dpi=300); plt.close()
    print("\nSaved three high-resolution PNG charts.")

if __name__ == "__main__":
    main()
