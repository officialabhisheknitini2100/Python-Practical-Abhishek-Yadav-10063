# Name: Abhishek Yadav
# Roll Number: 10063
# Unit: 2
# Question Number: 2.2
# Functional Data Pipeline & Recursive Toolkit

operation_count = 0

def fibonacci(n):
    global operation_count
    operation_count += 1
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    global operation_count
    operation_count += 1
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    global operation_count
    operation_count += 1
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    global operation_count
    operation_count += 1
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def greet(name="Student", message="Welcome"):
    return f"{message}, {name}!"

def demonstrate_scope():
    local_note = "This variable exists only inside this function."
    print("Local scope:", local_note)
    print("Global operation counter:", operation_count)

def transform_pipeline(numbers, discount=10):
    cleaned = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted_squared = list(map(lambda x: round((x * (1 - discount / 100)) ** 2, 2), evens))
    return cleaned, evens, discounted_squared

def main():
    while True:
        print("\n1.Fibonacci 2.Factorial 3.Recursive list sum")
        print("4.Binary search 5.Function arguments and scope")
        print("6.Lambda/filter/map pipeline 0.Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "0":
                break
            elif choice == "1":
                n = int(input("How many Fibonacci terms? "))
                if not 0 <= n <= 30:
                    raise ValueError("Enter a value from 0 to 30.")
                print([fibonacci(i) for i in range(n)])
            elif choice == "2":
                n = int(input("Enter a non-negative integer (0-900): "))
                if not 0 <= n <= 900:
                    raise ValueError("Enter a value from 0 to 900.")
                print("Factorial:", factorial(n))
            elif choice == "3":
                values = list(map(int, input("Enter integers separated by spaces: ").split()))
                print("Recursive sum:", recursive_sum(values))
            elif choice == "4":
                values = sorted(map(int, input("Enter sorted integers: ").split()))
                target = int(input("Target: "))
                print("Index:", recursive_binary_search(values, target))
            elif choice == "5":
                name = input("Name: ")
                print(greet(name=name, message="Hello"))
                print(greet())
                demonstrate_scope()
            elif choice == "6":
                values = list(map(float, input("Enter numbers separated by spaces: ").split()))
                discount = float(input("Discount percentage (0-100): "))
                if not 0 <= discount <= 100:
                    raise ValueError("Discount must be from 0 to 100.")
                cleaned, evens, output = transform_pipeline(values, discount)
                print("Cleaned (non-negative):", cleaned)
                print("Even values:", evens)
                print("Discounted then squared:", output)
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Input error:", error)
        print("Total recursive/function operations:", operation_count)

if __name__ == "__main__":
    main()
