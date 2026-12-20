# Name: Satyam Kumar Jaiswal
# Roll Number: RU-26-02336
# Unit: 1 | Question: 1.2
# Topic: Text Forensics & Password Policy Auditor

import re

def main():
    paragraph = input("Enter a multi-word paragraph: ")
    password = input("Enter a candidate password: ")

    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

    upper = sum(ch.isupper() for ch in paragraph)
    lower = sum(ch.islower() for ch in paragraph)
    digits = sum(ch.isdigit() for ch in paragraph)
    spaces = sum(ch.isspace() for ch in paragraph)
    special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

    print("\n========== TEXT REPORT ==========")
    print("Word count:", len(words))
    print("Sentence count:", len(sentences))
    print("Character count:", len(paragraph))
    print("Uppercase:", upper)
    print("Lowercase:", lower)
    print("Digits:", digits)
    print("Special symbols:", special)
    print("Spaces:", spaces)

    palindrome_words = [word for word in words
                        if len(word) > 1 and word.lower() == word.lower()[::-1]]
    print("Palindrome words:", palindrome_words if palindrome_words else "None")
    print("Reversed words:", [word[::-1] for word in words])

    masked = re.sub(r"([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[\w.-]+\.[A-Za-z]{2,})",
                    r"\1***\2", paragraph)
    masked = re.sub(r"\b(\d{2})\d{6,}(\d{2})\b", r"\1******\2", masked)
    print("Masked preview:", masked)

    checks = [
        ("Length is at least 10", len(password) >= 10),
        ("Contains uppercase and lowercase", any(c.isupper() for c in password)
         and any(c.islower() for c in password)),
        ("Contains a digit", any(c.isdigit() for c in password)),
        ("Contains a special symbol", any(not c.isalnum() and not c.isspace()
                                          for c in password)),
        ("Contains no spaces", not any(c.isspace() for c in password))
    ]
    print("\n========== PASSWORD AUDIT ==========")
    for rule, passed in checks:
        print(rule + ":", "PASS" if passed else "FAIL")
    score = sum(passed for _, passed in checks)
    print("Password strength:", score, "/ 5")

if __name__ == "__main__":
    main()
