"""
Grade Calculator Program
TASK 3: Conditional Statements & Logical Flow
Author: Rohith Arige
"""

def calculate_grade(marks):
    """
    Determines grade based on marks using conditional statements
    """
    # Handle invalid marks
    if marks < 0 or marks > 100:
        return "❌ Invalid marks! Please enter marks between 0 and 100."

    # Nested conditions to simulate business rules
    if marks >= 90:
        grade = "A+"
        message = "🌟 Excellent performance!"
    elif marks >= 80:
        grade = "A"
        message = "🎉 Very good job!"
    elif marks >= 70:
        grade = "B"
        message = "👍 Good performance!"
    elif marks >= 60:
        grade = "C"
        message = "🙂 Average performance."
    elif marks >= 40:
        grade = "D"
        message = "⚠️ Needs improvement."
    else:
        grade = "F"
        message = "❌ Failed. Better luck next time."

    # Logical operators example
    if grade == "A+" or grade == "A":
        message += " Keep it up!"

    return f"Marks: {marks}\nGrade: {grade}\nMessage: {message}"


# Main Program
try:
    user_marks = int(input("Enter your marks (0-100): "))
    result = calculate_grade(user_marks)
    print("\n--- Grade Result ---")
    print(result)

except ValueError:
    print("❌ Invalid input! Please enter numeric values only.")
