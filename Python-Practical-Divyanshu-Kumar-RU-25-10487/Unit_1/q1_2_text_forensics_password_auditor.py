"""
Name: Divyanshu Kumar
Roll Number: RU-25-10487
Unit: 1
Question Number: 1.2 - Text Forensics & Password Policy Auditor
"""

import re
import string


def mask_sensitive_info(text: str) -> str:
    """Mask email addresses and 10-digit phone numbers in the text."""
    def mask_email(match: re.Match) -> str:
        email = match.group(0)
        local, domain = email.split("@")
        masked_local = local[0] + "*" * max(1, len(local) - 2) + (local[-1] if len(local) > 1 else "")
        return f"{masked_local}@{domain}"

    def mask_phone(match: re.Match) -> str:
        phone = match.group(0)
        return "*" * (len(phone) - 4) + phone[-4:]

    text = re.sub(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", mask_email, text)
    text = re.sub(r"\b\d{10}\b", mask_phone, text)
    return text


def analyze_text(paragraph: str) -> None:
    words = paragraph.split()
    sentences = [s.strip() for s in re.split(r"[.!?]+", paragraph) if s.strip()]

    upper = sum(1 for c in paragraph if c.isupper())
    lower = sum(1 for c in paragraph if c.islower())
    digits = sum(1 for c in paragraph if c.isdigit())
    spaces = sum(1 for c in paragraph if c.isspace())
    specials = sum(1 for c in paragraph if c in string.punctuation)

    cleaned_words = [w.strip(string.punctuation) for w in words if w.strip(string.punctuation)]
    palindromes = [w for w in cleaned_words if len(w) > 1 and w.lower() == w.lower()[::-1]]
    reversed_words = " ".join(w[::-1] for w in words)

    print("\n--- TEXT FORENSICS REPORT ---")
    print(f"Word Count        : {len(words)}")
    print(f"Sentence Count    : {len(sentences)}")
    print(f"Uppercase Letters : {upper}")
    print(f"Lowercase Letters : {lower}")
    print(f"Digits            : {digits}")
    print(f"Special Symbols   : {specials}")
    print(f"Spaces/Whitespace : {spaces}")
    print(f"Palindrome Words  : {palindromes if palindromes else 'None'}")
    print(f"Reversed Words    : {reversed_words}")
    print(f"Masked Preview    : {mask_sensitive_info(paragraph)}")


def audit_password(password: str) -> None:
    rules = {
        "Length >= 10": len(password) >= 10,
        "Contains Upper & Lower Case": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains Digit": any(c.isdigit() for c in password),
        "Contains Special Symbol": any(c in string.punctuation for c in password),
        "No Spaces": not any(c.isspace() for c in password),
    }
    score = sum(rules.values())
    print("\n--- PASSWORD POLICY AUDIT ---")
    for rule, passed in rules.items():
        print(f"[{'PASS' if passed else 'FAIL'}] {rule}")
    print(f"Strength Score: {score}/5")


def main() -> None:
    paragraph = input("Enter a multi-word paragraph: ")
    password = input("Enter a candidate password: ")
    analyze_text(paragraph)
    audit_password(password)


if __name__ == "__main__":
    main()
