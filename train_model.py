import pandas as pd
import pickle
import os

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

data = pd.read_csv("student_data.csv")

# Create pass/fail result from G3 final marks
# G3 >= 10 means pass, otherwise fail
data["result"] = data["G3"].apply(lambda x: 1 if x >= 10 else 0)

# Features
X = data[["studytime", "absences", "G1", "G2"]]

# Target
y = data["result"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("Model Accuracy:", accuracy)

os.makedirs("model", exist_ok=True)

with open("model/student_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model saved successfully!")