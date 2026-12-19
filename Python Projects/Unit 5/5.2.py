import pandas as pd
import matplotlib.pyplot as plt

# Student Dataset (25 Students)
data = {
    "Name": [
        "Aman", "Riya", "Rahul", "Priya", "Neha",
        "Karan", "Anjali", "Rohit", "Simran", "Arjun",
        "Sneha", "Vikas", "Pooja", "Aditya", "Nisha",
        "Varun", "Meera", "Raj", "Kavita", "Amit",
        "Sakshi", "Manish", "Divya", "Harsh", "Isha"
    ],

    "Python": [
        85, 92, 65, 78, 55,
        88, 95, 72, 67, 90,
        82, 75, 93, 60, 86,
        70, 89, 76, 81, 68,
        94, 73, 87, 79, 91
    ],

    "Java": [
        80, 95, 70, 75, 60,
        85, 92, 68, 72, 88,
        90, 77, 85, 65, 82,
        74, 91, 80, 78, 69,
        96, 71, 89, 83, 94
    ],

    "Maths": [
        90, 88, 72, 85, 58,
        92, 96, 75, 70, 94,
        86, 80, 91, 65, 89,
        78, 93, 82, 84, 73,
        95, 76, 90, 87, 92
    ],

    "DBMS": [
        75, 90, 68, 80, 62,
        86, 94, 73, 65, 89,
        84, 79, 92, 70, 87,
        76, 90, 81, 85, 72,
        93, 78, 88, 82, 95
    ],

    "DSA": [
        88, 94, 60, 82, 55,
        90, 97, 70, 68, 92,
        85, 76, 95, 63, 88,
        72, 91, 79, 83, 65,
        96, 74, 89, 80, 93
    ]
}

df = pd.DataFrame(data)

subjects = ["Python", "Java", "Maths", "DBMS", "DSA"]

# Calculate Subject Averages
df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = df["Total"] / len(subjects)

subject_averages = df[subjects].mean()

# Grade Calculation
def calculate_grade(percentage):

    if percentage >= 90:
        return "A"

    elif percentage >= 80:
        return "B"

    elif percentage >= 70:
        return "C"

    elif percentage >= 40:
        return "D"

    else:
        return "F"


df["Grade"] = df["Percentage"].apply(calculate_grade)

print("Student Performance Dataset:")
print(df)

print("\nSubject-wise Average Marks:")
print(subject_averages)

# Grade Distribution
grade_distribution = df["Grade"].value_counts().reindex(
    ["A", "B", "C", "D", "F"], fill_value=0
)

# --------------------------------
# 1. BAR CHART
# --------------------------------

plt.figure(figsize=(9, 6))

bars = plt.bar(
    subject_averages.index,
    subject_averages.values,
    label="Average Marks"
)

for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 0.5,
        f"{height:.1f}",
        ha="center"
    )

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)
plt.grid(axis="y", linestyle="--")
plt.legend()

plt.tight_layout()
plt.savefig("subject_average_bar.png", dpi=300)
plt.show()


# --------------------------------
# 2. PIE CHART
# --------------------------------

plt.figure(figsize=(8, 8))

explode = [
    0.1 if grade == grade_distribution.idxmax() else 0
    for grade in grade_distribution.index
]

plt.pie(
    grade_distribution.values,
    labels=grade_distribution.index,
    autopct="%1.1f%%",
    explode=explode,
    startangle=90
)

plt.title("Student Grade Distribution")
plt.legend(title="Grades")

plt.tight_layout()
plt.savefig("grade_distribution_pie.png", dpi=300)
plt.show()


# --------------------------------
# 3. HISTOGRAM
# --------------------------------

plt.figure(figsize=(9, 6))

plt.hist(
    df["Percentage"],
    bins=8,
    edgecolor="black",
    label="Student Percentages"
)

plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y", linestyle="--")
plt.legend()

plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.show()


print("\nAll Charts Generated Successfully!")

print("1. subject_average_bar.png")
print("2. grade_distribution_pie.png")
print("3. percentage_histogram.png")