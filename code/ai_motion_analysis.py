# AI Motion Analysis System

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Simulated movement sensor data
# Features: speed, acceleration, balance

X = np.array([
    [5, 2, 8],
    [6, 3, 7],
    [1, 1, 3],
    [8, 4, 9],
    [2, 1, 4],
    [7, 3, 8],
    [3, 2, 5],
    [9, 5, 10]
])

# Labels
# 0 = Walking
# 1 = Running

y = np.array([0, 1, 0, 1, 0, 1, 0, 1])

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# Train AI model
model = RandomForestClassifier(n_estimators=50)
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Accuracy
print("Model Accuracy:", accuracy_score(y_test, y_pred))

# Test new motion data
new_data = np.array([[6, 3, 8]])

prediction = model.predict(new_data)

if prediction[0] == 0:
    print("🚶 Detected Activity: Walking")
else:
    print("🏃 Detected Activity: Running")
