print('''
 __________
| ________ |
||12345678||
|""""""""""|
|[M|#|C][-]|
|[7|8|9][+]|
|[4|5|6][x]|
|[1|2|3][%]|
|[.|O|:][=]|
 ----------

Calculator
''')

def subtract(n1, n2):
    return n1 - n2

def add(n1, n2):
    return n1 + n2

def multiply(n1, n2):
    return n1 * n2 

def divide(n1, n2):
    if n2 == 0:
        print("Cannot divide by zero!")
        return n1
    return n1 // n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

# First input
current_result = int(input("Enter first number: "))

while True:
    next_number = int(input("Enter next number: "))
    
    operation = input(
        "Choose operation (+, -, *, /): "
    )

    if operation not in operations:
        print("Invalid operation")
        continue

    current_result = operations[operation](current_result, next_number)
    print("Current Result:", current_result)

    choice = input("Do you want to continue with this result? (Y/N): ").upper()

    if choice == "N":
        print("Final Result:", current_result)
        break
    elif choice != "Y":
        print("Invalid choice, exiting.")
        break
