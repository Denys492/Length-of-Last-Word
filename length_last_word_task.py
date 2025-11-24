#!/usr/bin/env python3
"""★ Завдання 9 — Length of Last Word
Користувач вводить речення, програма повертає довжину останнього слова.
"""

def length_of_last_word(s: str) -> int:
    words = s.strip().split()
    if not words:
        return 0
    return len(words[-1])

def main():
    print("★ Завдання 9 — Length of Last Word")
    text = input("Введіть речення: ")
    print("Довжина останнього слова:", length_of_last_word(text))

if __name__ == "__main__":
    main()
