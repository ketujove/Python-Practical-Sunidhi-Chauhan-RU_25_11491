# Fault-Tolerant Scientific Calculator & Logger

import math

history = []


# Custom Exception
class NegativeSqrtError(Exception):
    pass


# Calculator Functions
def calculate(choice, a, b=None):

    if choice == '1':
        return a + b

    elif choice == '2':
        return a - b

    elif choice == '3':
        return a * b

    elif choice == '4':
        return a / b

    elif choice == '5':
        return a ** b

    elif choice == '6':
        if a < 0:
            raise NegativeSqrtError("Square root of negative number is not allowed.")
        return math.sqrt(a)

    elif choice == '7':
        if a <= 0:
            raise ValueError("Logarithm requires a positive number.")
        return math.log(a)

    elif choice == '8':
        return math.sin(math.radians(a))

    elif choice == '9':
        return math.cos(math.radians(a))

    elif choice == '10':
        return math.tan(math.radians(a))

    else:
        raise ValueError("Invalid operation selected.")


# Main Program
while True:

    print("\n===== SCIENTIFIC CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Tangent")
    print("11. Show History")
    print("12. Exit")

    choice = input("Enter your choice: ")

    if choice == '12':
        print("Calculator Closed.")
        break

    if choice == '11':
        print("\nCalculation History:")
        for item in history:
            print(item)
        continue

    try:

        if choice in ['1', '2', '3', '4', '5']:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            result = calculate(choice, a, b)

        elif choice in ['6', '7', '8', '9', '10']:
            a = float(input("Enter number: "))
            result = calculate(choice, a)

        else:
            raise ValueError("Invalid choice.")

    except NegativeSqrtError as e:
        print("Custom Error:", e)

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    except OverflowError:
        print("Error: Result is too large.")

    except ValueError as e:
        print("Value Error:", e)

    else:
        print("Result:", result)
        history.append(f"Operation {choice}: Result = {result}")

    finally:
        print("Calculation audit completed.")


print("\nFinal Calculation History:")
for item in history:
    print(item)