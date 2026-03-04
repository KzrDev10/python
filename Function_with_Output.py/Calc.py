from math import sqrt

def add(n1,n2):
    '''Add 2 numbers'''
    return n1 + n2

def subtract(n1,n2):
    '''subtract 2 numbers'''
    return n1 - n2

def multiply(n1,n2):
    ''' multiply 2 numbers'''
    return n1 * n2

def divide(n1,n2):
    '''divides 2 numbers'''
    return n1 / n2

def square_root(n1):
    return sqrt(n1)

operations = {
    "+": add,
    "-":subtract,
    "*":multiply,
    "/":divide,
    "#":square_root
}

num1 = float (input("What's the first number: "))

for operation in operations:
        print(operation)

continue_program = True

while continue_program:
    
    operation_symbol = input("Pick an operation from the line above: ")

    if operation_symbol == "#":
        # Square root only needs 1 number
        operation_picked = operations[operation_symbol]
        answer = operation_picked(num1)
        print(f"√{num1} = {answer}")

    num2 = float(input("\n What's the second number: "))

    operation_picked = operations[operation_symbol]

    answer = operation_picked(num1,num2)

    print(f"{num1} {operation_symbol} {num2} = {answer}")

    if input("Do you want to continue with your previous answer 'y' for yes and 'n' for no: ") == 'y':
        num1 = answer
    else:
         continue_program = False
    
    