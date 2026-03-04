import random
#this is so we can use random

#for module first you need a file to import then import the file as "import "name of file""
#like to link different code
#if it were all in one code it will get confusing 
#like a car with different parts all those parts are made seperately
#thats why we seperate them into modules

import module_for_Random_and_module

#this for random  whole number it includes the last number too adn first

random_number = random.randint(1,10)
print(f'Random number between 1 and 10 is {random_number}')


#this for random float number between 0 and 1
random_float = random.random()
print(random_float)


# to do float of 0 - 5
random_float_2 = random_float * 5
#this includes everyting between 0 and 5
print(random_float_2)

#to access whats in your module do name of file . variable needed
print(module_for_Random_and_module.pi)