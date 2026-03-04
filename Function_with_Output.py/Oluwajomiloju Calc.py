

def add(n1,n2):
    '''Add 2 numbers'''
    return n1 + n2

def subtract(n1,n2):
    '''subtract 2 numbers'''
    return n1 - n2

def Multiply(n1,n2):
    ''' multiply 2 numbers'''
    return n1 * n2

def Divide(n1,n2):
    '''divides 2 numbers'''
    return n1 / n2

operations = {
    "+": add,
    "-":subtract,
    "*":Multiply,
    "/":Divide
}


for operation in operations:
        print(operation)

continue_program = True

while continue_program:
    print("Welcome to the Calculator!")
    operation_symbol = input("Pick an operation from the line above: ")
    num1 = int(input("\nWhat's the first number: "))
    num2 = int(input("\nWhat's the second number: "))

    operation_picked = operations[operation_symbol]

    first_answer = operation_picked(num1,num2)

    print(f"{num1} {operation_symbol} {num2} = {first_answer}")

   

    retry = input("Type y to retry and n to end program: ").lower()
    if retry == 'n':
        continue_program = False
    else:
        operation_symbol = input("Pick an operation from the line above: ")
        use_answer = input("Do you want to use the value gotten in the last operation in your next operation? \n y or n\n").lower()
    
        if use_answer == "y":
            num1 = first_answer 
            num2 = int(input("What is the next number: "))
            second_answer = operation_picked(num1,num2)

        else:
            num1 = int(input("What is the first number? "))
            num2 = int(input("Whats the next number: ")) 
            second_answer = operation_picked(num1, num2)

        print(f"{num1} {operation_symbol} {num2} = {second_answer}")




            