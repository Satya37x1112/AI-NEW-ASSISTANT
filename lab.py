from sklearn.tree import DecisionTreeClassifier
# Training data: [study_hours, sleep_hours]
X = [[5, 7], [2, 5], [8, 6], [1, 4], [6, 8]]
y = ["Pass", "Fail", "Pass", "Fail", "Pass"]

# Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# Prediction
prediction = model.predict([[3, 6]])  # 3 hours study, 6 hours sleep
print("Prediction:", prediction[0])