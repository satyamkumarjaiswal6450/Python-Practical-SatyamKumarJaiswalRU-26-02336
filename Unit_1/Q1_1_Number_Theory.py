# Name: Satyam Kumar Jaiswal
# Roll Number: RU-26-02336
# Unit: 1 | Question: 1.1
# Topic: Menu-Driven Number Theory & Pattern Suite

import math

def read_int(message, minimum=None):
    while True:
        try:
            number = int(input(message))
            if minimum is not None and number < minimum:
                print("Enter a number greater than or equal to", minimum)
                continue
            return number
        except ValueError:
            print("Invalid input. Please enter an integer.")

def prime_check_and_factors():
    number = read_int("Enter a positive integer: ", 1)
    factors = [i for i in range(1, number + 1) if number % i == 0]
    print("Factors:", factors)
    print("Prime number" if len(factors) == 2 else "Not a prime number")

def armstrong_and_palindrome():
    number = read_int("Enter a non-negative integer: ", 0)
    digits = str(number)
    power = len(digits)
    total = sum(int(digit) ** power for digit in digits)
    print("Armstrong number" if total == number else "Not an Armstrong number")
    print("Palindrome number" if digits == digits[::-1] else "Not a palindrome")

def gcd_lcm():
    a = read_int("Enter first integer: ")
    b = read_int("Enter second integer: ")
    gcd = math.gcd(a, b)
    lcm = abs(a * b) // gcd if gcd != 0 else 0
    print("GCD:", gcd)
    print("LCM:", lcm)

def numeric_pyramid():
    rows = read_int("Enter number of rows: ", 1)
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

def main():
    while True:
        print("\n===== NUMBER THEORY MENU =====")
        print("1. Prime factors and prime check")
        print("2. Armstrong and palindrome")
        print("3. GCD and LCM")
        print("4. Numeric pyramid")
        print("5. Future option (placeholder)")
        print("0. Exit")
        choice = input("Enter choice: ").strip()
        if choice == "0":
            print("Program ended.")
            break
        elif choice == "1":
            prime_check_and_factors()
        elif choice == "2":
            armstrong_and_palindrome()
        elif choice == "3":
            gcd_lcm()
        elif choice == "4":
            numeric_pyramid()
        elif choice == "5":
            pass
            print("Future option is reserved.")
        else:
            print("Invalid choice.")
            continue

if __name__ == "__main__":
    main()
