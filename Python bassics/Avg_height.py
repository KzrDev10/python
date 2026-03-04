heights = input("Input a list of heights ").split(" ")

for n in range(0, len(heights)):
    heights[n] = int(heights[n])
total_height = 0
number_of_students = 0

for height in heights:
    total_height += height

for student in heights:
    number_of_students += 1


avg_height = round(total_height/number_of_students)