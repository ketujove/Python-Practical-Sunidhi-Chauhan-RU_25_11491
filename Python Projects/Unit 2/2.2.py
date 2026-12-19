# Functional Data Pipeline & Recursive Toolkit

operations = 0


# Recursive Functions
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


def recursive_sum(numbers):
    if len(numbers) == 0:
        return 0
    return numbers[0] + recursive_sum(numbers[1:])


def binary_search(arr, target):
    if len(arr) == 0:
        return False

    mid = len(arr) // 2

    if arr[mid] == target:
        return True
    elif target < arr[mid]:
        return binary_search(arr[:mid], target)
    else:
        return binary_search(arr[mid + 1:], target)


# Default and Keyword Arguments
def greet(name, message="Welcome"):
    print(message, name)


# Local and Global Scope
def count_operation():
    global operations
    operations += 1


# Data Transformation Pipeline
def data_pipeline(numbers):

    clean_data = list(filter(lambda x: x >= 0, numbers))

    even_numbers = list(filter(lambda x: x % 2 == 0, clean_data))

    discounted = list(map(lambda x: x * 0.9, even_numbers))

    squared = list(map(lambda x: x ** 2, even_numbers))

    print("Original Data:", numbers)
    print("Cleaned Data:", clean_data)
    print("Even Numbers:", even_numbers)
    print("Discounted Values:", discounted)
    print("Squared Values:", squared)


# Main Menu
while True:

    print("\n===== FUNCTIONAL DATA TOOLKIT =====")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Recursive Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Data Transformation Pipeline")
    print("7. Show Total Operations")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        n = int(input("Enter number: "))
        if n < 0:
            print("Enter a non-negative number.")
        else:
            count_operation()
            print("Fibonacci:", [fibonacci(i) for i in range(n)])

    elif choice == '2':
        n = int(input("Enter number: "))
        if n < 0:
            print("Enter a non-negative number.")
        else:
            count_operation()
            print("Factorial:", factorial(n))

    elif choice == '3':
        numbers = list(map(int, input("Enter numbers separated by space: ").split()))
        count_operation()
        print("Sum:", recursive_sum(numbers))

    elif choice == '4':
        numbers = sorted(map(int, input("Enter sorted numbers: ").split()))
        target = int(input("Enter element to search: "))
        count_operation()
        print("Found:", binary_search(numbers, target))

    elif choice == '5':
        name = input("Enter name: ")
        greet(name)
        greet(name, message="Hello")
        count_operation()

    elif choice == '6':
        numbers = list(map(int, input("Enter numbers: ").split()))
        count_operation()
        data_pipeline(numbers)

    elif choice == '7':
        print("Total Operations:", operations)

    elif choice == '8':
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Try again.")