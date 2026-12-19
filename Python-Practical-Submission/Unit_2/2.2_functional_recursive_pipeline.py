# Name: Kunal Kumar | Roll No: RU-25-10725 | Unit: 2 | Question: 2.2
"""Recursive toolkit, scope examples, and functional data pipeline."""

operations = 0

def fibonacci(n):
    if n <= 1: return n
    return fibonacci(n-1) + fibonacci(n-2)

def factorial(n):
    if n < 0: raise ValueError("Factorial is not defined for negatives.")
    return 1 if n <= 1 else n * factorial(n-1)

def recursive_sum(values):
    return 0 if not values else values[0] + recursive_sum(values[1:])

def binary_search(items, target, low=0, high=None):
    if high is None: high = len(items)-1
    if low > high: return -1
    mid = (low + high)//2
    if items[mid] == target: return mid
    return binary_search(items, target, low, mid-1) if target < items[mid] else binary_search(items, target, mid+1, high)

def track(value=1, *, label="operation"):
    global operations
    operations += value
    print(f"{label}: total operations = {operations}")

def main():
    while True:
        print("\n1 Fibonacci  2 Factorial  3 Recursive list sum/search  4 Data pipeline  0 Exit")
        choice = input("Choice: ")
        try:
            if choice == "0": break
            if choice == "1":
                n = int(input("How many terms? "))
                if not 0 <= n <= 30: raise ValueError("Choose 0 to 30 terms.")
                print([fibonacci(i) for i in range(n)])
            elif choice == "2":
                print("Factorial:", factorial(int(input("Number: "))))
            elif choice == "3":
                values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
                print("Recursive sum:", recursive_sum(values))
                target = int(input("Search value: "))
                print("Sorted list:", values, "| Index:", binary_search(values, target))
            elif choice == "4":
                values = list(map(float, input("Enter numbers separated by spaces: ").split()))
                cleaned = list(filter(lambda x: x >= 0, values))
                evens = list(filter(lambda x: x % 2 == 0, cleaned))
                transformed = list(map(lambda x: round((x * 0.90) ** 2, 2), evens))
                print("Cleaned:", cleaned, "\nEven values:", evens, "\nDiscounted then squared:", transformed)
            else:
                print("Invalid option."); continue
            track(label="completed task")
        except ValueError as exc:
            print("Input error:", exc)

if __name__ == "__main__":
    main()
