
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score


hours = np.array([1, 2, 3, 4, 5, 6, 7, 8]).reshape(-1, 1)

scores = np.array([35, 40, 50, 55, 65, 70, 80, 85])

model = LinearRegression()


model.fit(hours, scores)


prediction = model.predict([[9]])

print("Predicted score:", prediction[0])

r2 = model.score(hours, scores)

print("R2 Score:", r2)

# Step 6: Visualize
plt.scatter(hours, scores, label="Actual scores")
plt.plot(hours, model.predict(hours), label="Regression line")

plt.xlabel("Study Hours")
plt.ylabel("Exam Scores")
plt.title("Simple Linear Regression")
plt.legend()
plt.show()

model.fit(hours, scores)


prediction = model.predict([[9]])

print("Predicted score for 9 hours:", prediction[0])


r2 = model.score(hours, scores)

print("R2 Score:", r2)