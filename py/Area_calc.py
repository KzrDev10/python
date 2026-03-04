import math
height = int(input("Give your height: "))
width = int(input("Give the width: "))
coverage = 5

def cans_of_paint(height,width,coverage):
    area = (height * width)
    num_of_can =  math.ceil(area/coverage)

    print(f"Youll need {num_of_can} cans of paint")
cans_of_paint(height,width,coverage)
