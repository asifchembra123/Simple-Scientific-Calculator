import math

def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a,b):
    return a * b

def divide(a,b):
    if b == 0:
        return "Cannot divide by 0"
    return a / b

def square_root(a):
    if a < 0:
        return "Cannot find negative number"
    return math.sqrt(a)

def power(a,b):
    return math.pow(a,b)

def trigonometric(func,angle):
    rad = math.radians(angle)
    if func == "sin":
        return math.sin(rad)
    elif func == "cos":
        return math.cos(rad)
    elif func == "tan":
        return math.tan(rad)
    
def logarithm(a):
    if a <= 0:
        return "Logarithm undefined for 0 or negative numbers"
    return math.log10(a)

while True:
    print("\n--- Scientific Calculator ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Square Root")
    print("6. Exponentiation")
    print("7. Trigonometric Functions (sin, cos, tan)")
    print("8. Logarithm (base 10)")
    print("9. Exit")

    try:
        choice = int(input("Enter your choice (1-9): "))

        if choice == 9:
            print("Exited. Thank you!")
            break

        elif choice in [1,2,3,4,6]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == 1:
                print("Result:",add(a,b))
            elif choice == 2:
                print("Result:",subtract(a,b))
            elif choice == 3:
                print("Result:",multiply(a,b))
            elif choice == 4:
                print("Result:",divide(a,b))
            elif choice == 6:
                print("Result:",power(a,b))

        elif choice == 5:
                a = float(input("Enter number: "))
                print("Result:",square_root(a))

        elif choice == 7:
                angle = float(input("Enter angle in degrees: "))
                func = input("Enter function (sin/cos/tan): ").lower()
                
                if func in ["sin", "cos", "tan"]:
                    print("Result:",trigonometric(func,angle))
                else:
                    print("Invalid trigonometric function")

        elif choice == 8:
                a = float(input("Enter number: "))
                print("Result:",logarithm(a))

        else:
                print("Invalid choice! Please select between 1 and 9.")

    except ValueError:
        print("Invalid input! Please enter numeric values only.")


