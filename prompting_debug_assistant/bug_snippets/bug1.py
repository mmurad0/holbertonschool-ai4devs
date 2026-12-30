def calculate_grades(students):
    results = {}
    for student in students
        name = student["name"]
        score = student["score"]
        if score >= 90:
            grade = "A"
        elif score >= 80:
            grade = "B"
        elif score >= 70:
            grade = "C"
        elif score >= 60:
            grade = "D"
        else:
            grade = "F"
        results[name] = grade
    return results
records = [
    {"name": "Ali", "score": 92},
    {"name": "Leyla", "score": 78},
    {"name": "Murad", "score": 55},
]
print(calculate_grades(records))
