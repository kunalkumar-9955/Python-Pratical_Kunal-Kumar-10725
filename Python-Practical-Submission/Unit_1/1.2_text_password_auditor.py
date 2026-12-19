# Name: Kunal Kumar | Roll No: RU-25-10725 | Unit: 1 | Question: 1.2
"""Text forensics and password policy auditor."""

import re

def audit_password(password):
    rules = {
        "At least 10 characters": len(password) >= 10,
        "Uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "No spaces": not any(c.isspace() for c in password),
    }
    for rule, passed in rules.items():
        print(f"{'PASS' if passed else 'FAIL'}: {rule}")
    score = sum(rules.values())
    print(f"Password strength: {score}/5")

def main():
    paragraph = input("Enter a paragraph: ")
    password = input("Enter candidate password: ")
    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
    print("\n--- TEXT REPORT ---")
    print("Words:", len(words), "| Sentences:", len(sentences))
    print("Characters:", len(paragraph))
    print("Uppercase:", sum(c.isupper() for c in paragraph))
    print("Lowercase:", sum(c.islower() for c in paragraph))
    print("Digits:", sum(c.isdigit() for c in paragraph))
    print("Spaces:", sum(c.isspace() for c in paragraph))
    print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in paragraph))
    palindrome = [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()]
    print("Palindrome words:", palindrome)
    print("Reversed words:", [w[::-1] for w in words])
    masked = re.sub(r"(\b[\w.+-]{2})[\w.+-]*(@[\w.-]+\.\w+\b)", r"\1***\2", paragraph)
    masked = re.sub(r"\b(\d{2})\d{6,}(\d{2})\b", r"\1******\2", masked)
    print("Masked preview:", masked)
    print("\n--- PASSWORD POLICY ---")
    audit_password(password)

if __name__ == "__main__":
    main()
