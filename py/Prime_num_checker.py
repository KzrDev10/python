number = int(input("Check this number:"))



def prime_num(number):
    is_prime = True
    for num in range(2,number):
        if number % num == 0:
            is_prime = False
            print(f"{number} is not a prime question")
        if is_prime:
            print(f"{number} is  a prime")
prime_num(number)
