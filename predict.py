import joblib

model = joblib.load("student_model.pkl")

hours = float(input("Enter hours studied per day: "))
attendance = float(input("Enter attendance percentage: "))
assignments = float(input("Enter assignments completed: "))

prediction = model.predict([[hours, attendance, assignments]])

print(f"\nPredicted Final Marks: {round(prediction[0], 2)}")
