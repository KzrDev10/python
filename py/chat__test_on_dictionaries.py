student_scores = {
    "James": 90,
    "Beth": 91,
    "Jefferey": 67
}
highest = 0
for students in student_scores:
    if student_scores[students] > highest:
        highest = student_scores[students]   
print(f"The highest score is {highest}")