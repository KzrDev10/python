student_score = {"Harry": 81,
                 "Ron": 78,
                 "Heromione": 99,
                 "Draco": 74,
                 "Neville": 62,
}

grades = {}

for student in student_score:
    score = student_score[student]
    if score > 90:
        grades[student] = "Outstanding"
    elif score > 80:
        grades[student] = "Exceed Expectations"
    elif score > 70:
        grades[student] = "Acceptable"
    else:
        grades[student] = "Fail"

print(grades)
