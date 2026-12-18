# Name: Khushi Kumari
# Roll Number: RU-25-10679
# Unit: 2
# Question Number: 2.2
# Functional Data Pipeline & Recursive Toolkit

operations_count = 0

def track_operation():
    global operations_count
    operations_count += 1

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

def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def greet(name="Student"):
    track_operation()
    return f"Hello, {name}!"

def add(a, b):
    track_operation()
    return a + b

def main():
    global operations_count
    while True:
        print("\nFUNCTIONAL DATA PIPELINE")
        print("1. Fibonacci  2. Factorial  3. Recursive list sum")
        print("4. Binary search  5. Lambda/filter/map pipeline")
        print("6. Scope and arguments demo  0. Exit")
        choice = input("Choose an option: ")

        try:
            if choice == "1":
                n = int(input("Enter number of terms (0-20): "))
                if not 0 <= n <= 20:
                    print("Enter a value from 0 to 20.")
                    continue
                print([fibonacci(i) for i in range(n)])
                track_operation()
            elif choice == "2":
                n = int(input("Enter a non-negative integer (0-900): "))
                if not 0 <= n <= 900:
                    print("Enter a value from 0 to 900.")
                    continue
                print("Factorial:", factorial(n))
                track_operation()
            elif choice == "3":
                values = list(map(int, input("Enter integers separated by spaces: ").split()))
                print("Recursive sum:", recursive_sum(values))
                track_operation()
            elif choice == "4":
                values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
                target = int(input("Value to find: "))
                print("Sorted list:", values)
                print("Index:", binary_search(values, target))
                track_operation()
            elif choice == "5":
                values = list(map(float, input("Enter numbers separated by spaces: ").split()))
                cleaned = list(filter(lambda x: x >= 0, values))
                evens = list(filter(lambda x: x % 2 == 0, cleaned))
                transformed = list(map(lambda x: round(x * x * 0.90, 2), evens))
                print("Non-negative values:", cleaned)
                print("Even values:", evens)
                print("Squared values after 10% discount:", transformed)
                track_operation()
            elif choice == "6":
                name = input("Enter name (blank for default): ").strip()
                print(greet(name) if name else greet())
                a = int(input("First number: "))
                b = int(input("Second number: "))
                print("Keyword-argument addition:", add(a=a, b=b))
                print("Local variable example: local_value = 100")
                local_value = 100
                print("Local value:", local_value, "| Global operation count:", operations_count)
            elif choice == "0":
                print("Total operations executed:", operations_count)
                break
            else:
                print("Invalid choice.")
        except ValueError:
            print("Invalid input. Please enter the requested numeric values.")

if __name__ == "__main__":
    main()
