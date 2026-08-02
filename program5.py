import pandas as pd
from sklearn.linear_model import LinearRegression

# Sample dataset
data = {
    'Hours_Studied': [1, 2, 3, 4, 5, 6, 7, 8],
    'Marks': [20, 30, 40, 50, 60, 65, 75, 85]
}

df = pd.DataFrame(data)

X = df[['Hours_Studied']]
y = df['Marks']

model = LinearRegression()
model.fit(X, y)

hours = float(input("Enter study hours: "))
prediction = model.predict([[hours]])

print(f"Predicted Marks: {prediction[0]:.2f}")