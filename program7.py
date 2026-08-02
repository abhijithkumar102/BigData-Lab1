import pandas as pd

# Student dataset
students = {
    'Name': ['Rahul', 'Anjali', 'Kiran', 'Sneha', 'Ravi', 'Priya'],
    'Math': [85, 78, 90, 65, 88, 72],
    'Science': [80, 82, 91, 70, 85, 75],
    'English': [78, 85, 88, 72, 90, 80]
}

df = pd.DataFrame(students)

# Calculate total and average
df['Total'] = df[['Math', 'Science', 'English']].sum(axis=1)
df['Average'] = df['Total'] / 3

# Assign grades
def grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    else:
        return "Fail"

df['Grade'] = df['Average'].apply(grade)

print("\nStudent Report")
print(df)

print("\nHighest Scorer")
print(df.loc[df['Total'].idxmax()])

print("\nAverage Marks")
print(df[['Math', 'Science', 'English']].mean())