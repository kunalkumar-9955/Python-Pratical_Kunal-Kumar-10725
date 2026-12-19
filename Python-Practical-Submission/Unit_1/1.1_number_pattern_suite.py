# Name: Kunal Kumar | Roll No: RU-25-10725 | Unit: 1 | Question: 1.1
"""Menu-driven number theory and numeric pattern suite."""

def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))

def is_armstrong(n):
    digits = str(abs(n))
    return n >= 0 and sum(int(x) ** len(digits) for x in digits) == n

def is_palindrome(n):
    return str(n) == str(n)[::-1]

def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)

def main():
    while True:
        print("\n1.Prime factors/check  2.Armstrong/palindrome  3.GCD/LCM")
        print("4.Numeric pyramid  5.Future option  0.Exit")
        choice = input("Choose: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        if choice not in {"1","2","3","4","5"}:
            print("Invalid choice. Try again.")
            continue
        if choice == "5":
            pass  # Placeholder for a future feature.
            print("This option will be added later.")
            continue
        try:
            if choice in {"1","2"}:
                n = int(input("Enter an integer: "))
                if choice == "1":
                    print("Prime:", is_prime(n))
                    print("Prime factors:", prime_factors(abs(n)) if n else "Not defined for zero")
                else:
                    print("Armstrong:", is_armstrong(n))
                    print("Palindrome:", is_palindrome(n))
            elif choice == "3":
                a, b = int(input("First integer: ")), int(input("Second integer: "))
                g = gcd(a, b)
                print("GCD:", g, "LCM:", abs(a*b)//g if g else 0)
            else:
                rows = int(input("Number of rows (1-9): "))
                if not 1 <= rows <= 9:
                    raise ValueError("Rows must be between 1 and 9.")
                for i in range(1, rows + 1):
                    print(" ".join(str(j) for j in range(1, i + 1)))
        except ValueError as exc:
            print("Invalid input:", exc)

if __name__ == "__main__":
    main()
