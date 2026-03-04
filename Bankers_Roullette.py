import random
    #comma is important
names_str = input("Give me everybody's names separated by a comma. ")

   
Names = names_str.split(",")
#Names have been put into a list seperated by coma

  
#to chose random person from list    

buyer = random.choice(Names)


print(f'{buyer} is going to pay for the meal today')

