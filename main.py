#================================================================================================
# INTERACTIVE CALCULATOR
#================================================================================================

# MATHEMATICAL FUNCTIONS

def addition(a, b):
    return a + b # some 

def subtraction(a, b):
    return  a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    return a / b

def modulus(a, b):
    return a % b

def exponentation(a, b):
    return  a ** b

# MENU FUNCTION
def display_menu():

            print("=======================CALCULATOR=================== \n"
                "\n"
                "Select an operation: \n"
                "\n"
                "1.Addition \n"
                "2.Subtraction \n"
                "3.Multiplication \n"
                "4.Division \n"
                "5.Modulus \n"
                "6.Exponentation \n"
                "7.Exit \n"
                "\n")
answer = "yes" # default value, sorta
try:
    while True:   
        if answer == "yes":
            display_menu()
            choice = int(input("Enter your choice:"))
            print("\n")

            if choice == 7:
                print("Calculation exited")
                break
            if choice not in [1, 2, 3, 4, 5, 6, 7,]:
                print("Invalid input")
                continue
            
            number_1 = float(input("Enter the first number:"))
            number_2 = float(input("Enter the second number:"))
            print("\n")

            if choice == 1:
                result = addition(number_1, number_2)
                operator = "+"
            elif choice == 2:
                result = subtraction(number_1, number_2)
                operator = "-"
            elif choice == 3:
                result = multiplication(number_1, number_2)
                operator = "*"
            elif choice == 4:
                result = division(number_1, number_2)
                operator = "/"
            elif choice == 5:
                result = modulus(number_1, number_2)
                operator = "%"
            elif choice == 6:
                result = exponentation(number_1, number_2)
                operator = "**"
            elif choice == 7:
                print("Calculation exited")
                break
            print(f"RESULT:{round(result, 2)} \n")
            
        elif answer == "no":
            print('Calculator closed.Goodbye!')
            break
        else:
            print("Invalid input")
        
        answer = input("Would you like to perform another calculation?(yes/no):\n").lower()

        print(f"CALCULATION HISTORY:\n"
              f"{number_1} {operator} {number_2} = {result}\n")

except ZeroDivisionError: # i thought that this is supposed to target a specific block that would make that error, but it turns out that its raised when the error happens regardless where the block is,and it also has to be in the end of the program
    print("Cant divide by zero!")        