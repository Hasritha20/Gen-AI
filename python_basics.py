# python_basics.py

# Function: numerical score -> letter grade
def get_grade(score: int) -> str:
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

# Test it
print(get_grade(95))   # Expect: A
print(get_grade(72))   # Expect: C
print(get_grade(50))   # Expect: F
