# Name: Satyam Kumar Jaiswal
# Roll Number: RU-26-02336
# Unit: 2 | Question: 2.2
# Topic: Functional Data Pipeline & Recursive Toolkit

operations = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def greet(name="Student"):
    return "Hello " + name

def student_details(name, course):
    return f"{name} studies {course}"

def main():
    global operations
    while True:
        print("\n===== FUNCTION TOOLKIT =====")
        print("1. Fibonacci  2. Factorial  3. Recursive list sum")
        print("4. Recursive binary search  5. Default/keyword arguments and scope")
        print("6. Lambda, filter and map pipeline  0. Exit")
        choice = input("Choice: ")
        if choice == "0":
            break
        operations += 1
        if choice == "1":
            n = int(input("Number of terms (1-20): "))
            if not 1 <= n <= 20:
                print("Enter a value from 1 to 20.")
            else:
                print([fibonacci(i) for i in range(n)])
        elif choice == "2":
            n = int(input("Enter n (0-900): "))
            if not 0 <= n <= 900:
                print("Enter a value from 0 to 900.")
            else:
                print("Factorial:", factorial(n))
        elif choice == "3":
            values = list(map(int, input("Enter integers separated by spaces: ").split()))
            print("Recursive sum:", recursive_sum(values))
        elif choice == "4":
            values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
            target = int(input("Target value: "))
            print("Sorted list:", values)
            print("Index:", recursive_binary_search(values, target, 0, len(values) - 1))
        elif choice == "5":
            print(greet())
            print(greet("Satyam"))
            print(student_details(course="AIML", name="Satyam"))
            print("Global operation count:", operations)
        elif choice == "6":
            values = list(map(float, input("Enter numbers separated by spaces: ").split()))
            clean = list(filter(lambda x: x >= 0, values))
            even_values = list(filter(lambda x: x % 2 == 0, clean))
            discounted = list(map(lambda x: round(x * 0.90, 2), clean))
            squared = list(map(lambda x: round(x ** 2, 2), clean))
            print("Clean non-negative values:", clean)
            print("Even values:", even_values)
            print("10% discounted values:", discounted)
            print("Squared values:", squared)
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
