
import pandas as pd
import matplotlib.pyplot as plt

# Read student dataset
data = pd.read_csv("dataset/students.csv")

# Display all student records
print("STUDENT PERFORMANCE ANALYSIS")
print(data)

# Display first 5 records
print("\nFIRST 5 STUDENTS")
print(data.head())

# Display dataset details
print("\nDATASET INFORMATION")
data.info()

# Check missing values
print("\nMISSING VALUES")
print(data.isnull().sum())



# STEP 5: STUDENT PERFORMANCE ANALYSIS

# Calculate total marks
data["total_marks"] = (
    data["maths"] +
    data["science"] +
    data["english"]
)

# Calculate average marks
data["average_marks"] = data["total_marks"] / 3

print("\nSTUDENT AVERAGE MARKS")
print(data[["name", "average_marks"]])

print("\nHIGHEST AVERAGE")
print(data["average_marks"].max())

print("\nLOWEST AVERAGE")
print(data["average_marks"].min())

print("\nCLASS AVERAGE")
print(data["average_marks"].mean())



# STEP 6: SUBJECT-WISE PERFORMANCE GRAPH

# Calculate subject averages
subject_average = data[
    ["maths", "science", "english"]
].mean()

# Create bar graph
plt.figure(figsize=(8, 5))

subject_average.plot(
    kind="bar",
    color=["skyblue", "lightgreen", "orange"]
)

plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)

plt.tight_layout()

# Save graph
plt.savefig("images/subject_performance.png")

# Display graph
plt.show()



# STEP 7: TOP 5 STUDENTS

top_students = data.sort_values(
    by="average_marks",
    ascending=False
).head(5)

print("\nTOP 5 PERFORMING STUDENTS")

print(
    top_students[
        ["name", "maths", "science", "english", "average_marks"]
    ]
)



# STEP 8: PERFORMANCE CATEGORIES

def performance_category(marks):
    if marks >= 90:
        return "Excellent"
    elif marks >= 75:
        return "Good"
    elif marks >= 50:
        return "Average"
    else:
        return "Needs Improvement"

data["performance"] = data["average_marks"].apply(
    performance_category
)

print("\nSTUDENT PERFORMANCE CATEGORIES")
print(data[["name", "average_marks", "performance"]])


# STEP 9: ATTENDANCE ANALYSIS

print("\nATTENDANCE ANALYSIS")

# Calculate average attendance
print("Average Attendance:")
print(data["attendance"].mean())

# Find students below 75% attendance
low_attendance = data[data["attendance"] < 75]

print("\nSTUDENTS WITH LOW ATTENDANCE")
print(low_attendance[["name", "attendance"]])

# Find students with good attendance
good_attendance = data[data["attendance"] >= 75]

print("\nSTUDENTS WITH GOOD ATTENDANCE")
print(good_attendance[["name", "attendance"]])

# STEP 10: SAVE ATTENDANCE REPORT

low_attendance.to_csv(
    "reports/low_attendance_report.csv",
    index=False
)

print("\nATTENDANCE REPORT SAVED SUCCESSFULLY!")

# STEP 11: SAVE STUDENT PERFORMANCE REPORT

data.to_csv(
    "reports/student_performance_report.csv",
    index=False
)

print("\nSTUDENT PERFORMANCE REPORT SAVED SUCCESSFULLY!")

# STEP 12: STUDENT PERFORMANCE GRAPH

import matplotlib.pyplot as plt

plt.figure(figsize=(12, 6))

plt.bar(data["name"], data["average_marks"])

plt.title("Student Performance Analysis")
plt.xlabel("Student Names")
plt.ylabel("Average Marks")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("reports/student_performance_graph.png")

plt.show()

print("\nSTUDENT PERFORMANCE GRAPH SAVED SUCCESSFULLY!")

# STEP 13: SUBJECT PERFORMANCE REPORT

subject_average = data[
    ["maths", "science", "english"]
].mean()

print("\nSUBJECT PERFORMANCE REPORT")
print(subject_average)

subject_average.to_csv(
    "reports/subject_performance_report.csv"
)

print("\nSUBJECT REPORT SAVED SUCCESSFULLY!")

# STEP 14: STUDENT PERFORMANCE DASHBOARD

print("\n" + "=" * 45)
print("       STUDENT PERFORMANCE DASHBOARD")
print("=" * 45)

print("Total Students:", len(data))

print("Class Average Marks:",
      round(data["average_marks"].mean(), 2))

print("Highest Marks:",
      data["average_marks"].max())

print("Lowest Marks:",
      data["average_marks"].min())

print("Average Attendance:",
      round(data["attendance"].mean(), 2))

print("\nPERFORMANCE CATEGORY COUNT")

print(data["performance"].value_counts())

print("\nLOW ATTENDANCE STUDENTS:",
      len(low_attendance))

print("=" * 45)
print("       DASHBOARD COMPLETED")
print("=" * 45)
