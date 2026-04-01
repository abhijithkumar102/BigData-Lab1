import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm
from sklearn.linear_model import LinearRegression
from pulp import LpMaximize, LpProblem, LpVariable


# 1. DESCRIPTIVE ANALYTICS
def descriptive_analysis(df):
    print("--- Descriptive Analytics ---")

    summary = df.groupby('Study_Group')['GPA'].mean()
    print("Average GPA by Study Group Type:")
    print(summary)

    avg_attendance = df['Attendance_Rate'].mean()
    print(f"\nOverall Class Attendance Rate: {avg_attendance:.1%}")

    top_performer = df.loc[df['GPA'].idxmax()]
    print(f"Top Performer: {top_performer['Student_Name']} with GPA {top_performer['GPA']}\n")


# 2. DIAGNOSTIC ANALYTICS
def diagnostic_analysis(df):
    print("--- Diagnostic Analytics ---")

    correlation = df['GPA'].corr(df['Study_Hours_Weekly'])
    print(f"Correlation between Study Hours and GPA: {correlation:.2f}")

    X = df[['Study_Hours_Weekly', 'Attendance_Rate', 'Previous_Exam_Score']]
    y = df['GPA']

    X = sm.add_constant(X)
    model = sm.OLS(y, X).fit()

    print("\nFactors impacting Student Success:")
    print(model.params)
    print()


# 3. PREDICTIVE ANALYTICS
def predictive_analysis(df):
    print("--- Predictive Analytics ---")

    X = df[['Study_Hours_Weekly', 'Previous_Exam_Score']].values
    y = df['Final_Exam_Projection'].values

    model = LinearRegression().fit(X, y)

    sample_student = np.array([[15, 75]])
    forecast = model.predict(sample_student)[0]

    print(f"Projected Final Exam Score: {forecast:.2f}/100")

    at_risk_count = len(df[df['Attendance_Rate'] < 0.75])
    print(f"Students at risk: {at_risk_count}\n")


# 4. PRESCRIPTIVE ANALYTICS
def prescriptive_action():
    print("--- Prescriptive Analytics ---")

    prob = LpProblem("Optimize_Tutoring", LpMaximize)

    math = LpVariable("Math_Hours", lowBound=0)
    science = LpVariable("Science_Hours", lowBound=0)

    prob += 5 * math + 4 * science

    prob += math + science <= 40
    prob += 20 * math + 15 * science <= 700

    prob.solve()

    print(f"Math Hours: {math.varValue}")
    print(f"Science Hours: {science.varValue}")
    print(f"Max Gain: {prob.objective.value()}\n")


# MAIN
if __name__ == "__main__":
    data = {
        'Student_Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
        'Study_Group': ['Peer', 'Independent', 'Peer', 'Tutor-Led', 'Independent'],
        'GPA': [3.8, 2.9, 3.5, 3.2, 3.9],
        'Study_Hours_Weekly': [12, 5, 10, 8, 15],
        'Attendance_Rate': [0.95, 0.70, 0.88, 0.80, 0.98],
        'Previous_Exam_Score': [85, 65, 78, 70, 92],
        'Final_Exam_Projection': [88, 68, 80, 75, 95]
    }

    df = pd.DataFrame(data)

    descriptive_analysis(df)
    diagnostic_analysis(df)
    predictive_analysis(df)
    prescriptive_action()