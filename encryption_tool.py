#!/usr/bin/env python3
"""
Encryption Toolkit
A learning tool for classical ciphers.

Features:
  - Caesar Cipher (encrypt/decrypt)
  - Vigenere Cipher (encrypt/decrypt)
  - Brute Force Attack
  - Frequency Analysis Attack
"""

from collections import Counter
import os

# -- CONSTANTS --
ENGLISH_FREQ = {
    'a': 8.2, 'b': 1.5, 'c': 2.8, 'd': 4.3, 'e': 12.7, 'f': 2.2,
    'g': 2.0, 'h': 6.1, 'i': 7.0, 'j': 0.15, 'k': 0.77, 'l': 4.0,
    'm': 2.4, 'n': 6.7, 'o': 7.5, 'p': 1.9, 'q': 0.095, 'r': 6.0,
    's': 6.3, 't': 9.1, 'u': 2.8, 'v': 0.98, 'w': 2.4, 'x': 0.15,
    'y': 2.0, 'z': 0.074
}


# -- CAESAR CIPHER --
def caesar_encrypt(text, shift):
    """Encrypt text using Caesar cipher with given shift."""
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result


def caesar_decrypt(text, shift):
    """Decrypt Caesar cipher (reverse the shift)."""
    return caesar_encrypt(text, -shift)


# -- VIGENERE CIPHER --
def vigenere_process(text, keyword, mode='encrypt'):
    """Encrypt or decrypt using Vigenere cipher."""
    result = ""
    keyword = keyword.upper()
    key_idx = 0

    for char in text:
        if char.isalpha():
            shift = ord(keyword[key_idx % len(keyword)]) - ord('A')
            if mode == 'decrypt':
                shift = -shift

            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
            key_idx += 1
        else:
            result += char
    return result


# -- ATTACKS --
def brute_force(ciphertext):
    """Try all 25 possible Caesar keys."""
    print(f"\n  Brute Force Attack")
    print(f"  {'—' * 50}")
    results = []
    for shift in range(1, 26):
        decrypted = caesar_decrypt(ciphertext, shift)
        results.append((shift, decrypted))
        display = decrypted[:60] + ('...' if len(decrypted) > 60 else '')
        print(f"  Key {shift:2d} | {display}")
    return results


def frequency_attack(ciphertext):
    """Use frequency analysis to find the most likely Caesar key."""
    letters = [c.lower() for c in ciphertext if c.isalpha()]
    total = len(letters)

    if total < 20:
        print("  Warning: Text too short for reliable frequency analysis (need 20+ letters)")
        print("  Falling back to brute force...\n")
        return brute_force(ciphertext)

    counts = Counter(letters)
    cipher_freq = {chr(i + ord('a')): (counts.get(chr(i + ord('a')), 0) / total) * 100
                   for i in range(26)}

    # Score each possible shift
    scores = []
    for shift in range(26):
        score = 0
        for i in range(26):
            eng_letter = chr(i + ord('a'))
            cipher_letter = chr((i + shift) % 26 + ord('a'))
            expected = ENGLISH_FREQ[eng_letter]
            observed = cipher_freq[cipher_letter]
            score += (observed - expected) ** 2 / (expected + 0.01)
        scores.append((shift, score))

    # Sort by score (lowest = best match)
    scores.sort(key=lambda x: x[1])

    print(f"\n  Frequency Analysis Results")
    print(f"  {'—' * 50}")
    print(f"  Top 3 most likely keys:\n")

    for rank, (shift, score) in enumerate(scores[:3], 1):
        decrypted = caesar_decrypt(ciphertext, shift)
        stars = "***" if rank == 1 else ("**" if rank == 2 else "*")
        display = decrypted[:55] + ('...' if len(decrypted) > 55 else '')
        print(f"  #{rank} Key={shift:2d} {stars}  | {display}")
        print(f"     Score: {score:.2f} (lower = better match to English)\n")

    return scores[0][0]  # Return best key


# -- ANALYSIS --
def analyze_text(text):
    """Show character frequency analysis of a text."""
    letters = [c.lower() for c in text if c.isalpha()]
    total = len(letters)

    if total == 0:
        print("  No letters to analyze.")
        return

    counts = Counter(letters)
    sorted_letters = sorted(counts.items(), key=lambda x: x[1], reverse=True)

    print(f"\n  Character Frequency Analysis")
    print(f"  Total letters: {total}")
    print(f"  {'—' * 60}")
    print(f"  {'Letter':<8} {'Count':<8} {'Freq %':<10} {'Bar':<20} {'(English)'}")
    print(f"  {'—' * 60}")

    for letter, count in sorted_letters:
        freq = (count / total) * 100
        bar = "#" * int(freq * 2)  # Visual bar
        eng_freq = ENGLISH_FREQ[letter]
        print(f"  {letter.upper():<8} {count:<8} {freq:<10.1f} {bar:<20} ({eng_freq:.1f}%)")


# -- USER INTERFACE --
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def print_banner():
    print("""
  ======================================================
  |         ENCRYPTION TOOLKIT                         |
  |         Built for Learning Cybersecurity            |
  ======================================================
  |                                                    |
  |   1.  Caesar Cipher  -> Encrypt                    |
  |   2.  Caesar Cipher  -> Decrypt                    |
  |   3.  Vigenere Cipher -> Encrypt                   |
  |   4.  Vigenere Cipher -> Decrypt                   |
  |   5.  Brute Force Attack (crack Caesar)            |
  |   6.  Frequency Analysis Attack (smart crack)      |
  |   7.  Analyze Text Frequencies                     |
  |   8.  Encrypt -> then Attack (full demo)           |
  |   0.  Exit                                         |
  |                                                    |
  ======================================================
    """)


def get_shift():
    while True:
        try:
            shift = int(input("  Enter shift key (1-25): "))
            if 1 <= shift <= 25:
                return shift
            print("  Must be between 1 and 25.")
        except ValueError:
            print("  Please enter a number.")


def get_keyword():
    while True:
        keyword = input("  Enter keyword (letters only): ").strip()
        if keyword.isalpha() and len(keyword) >= 2:
            return keyword
        print("  Keyword must be at least 2 letters, no numbers/symbols.")


def main():
    while True:
        clear_screen()
        print_banner()
        choice = input("  Choose an option: ").strip()

        if choice == '0':
            print("\n  Goodbye! Keep learning!\n")
            break

        elif choice == '1':
            print("\n  -- Caesar Cipher: ENCRYPT --")
            text = input("  Enter plaintext: ")
            shift = get_shift()
            result = caesar_encrypt(text, shift)
            print(f"\n  Encrypted (key={shift}): {result}")

        elif choice == '2':
            print("\n  -- Caesar Cipher: DECRYPT --")
            text = input("  Enter ciphertext: ")
            shift = get_shift()
            result = caesar_decrypt(text, shift)
            print(f"\n  Decrypted (key={shift}): {result}")

        elif choice == '3':
            print("\n  -- Vigenere Cipher: ENCRYPT --")
            text = input("  Enter plaintext: ")
            keyword = get_keyword()
            result = vigenere_process(text, keyword, 'encrypt')
            print(f"\n  Encrypted (keyword='{keyword}'): {result}")

        elif choice == '4':
            print("\n  -- Vigenere Cipher: DECRYPT --")
            text = input("  Enter ciphertext: ")
            keyword = get_keyword()
            result = vigenere_process(text, keyword, 'decrypt')
            print(f"\n  Decrypted (keyword='{keyword}'): {result}")

        elif choice == '5':
            print("\n  -- Brute Force Attack --")
            text = input("  Enter ciphertext to crack: ")
            brute_force(text)

        elif choice == '6':
            print("\n  -- Frequency Analysis Attack --")
            text = input("  Enter ciphertext to crack: ")
            frequency_attack(text)

        elif choice == '7':
            print("\n  -- Text Analysis --")
            text = input("  Enter text to analyze: ")
            analyze_text(text)

        elif choice == '8':
            print("\n  -- Full Demo: Encrypt -> Attack --")
            text = input("  Enter plaintext: ")
            shift = get_shift()
            encrypted = caesar_encrypt(text, shift)
            print(f"\n  Encrypted: {encrypted}")
            print(f"\n  Now attacking the ciphertext...")
            found_key = frequency_attack(encrypted)
            if isinstance(found_key, int):
                print(f"\n  Attack found key={found_key}, actual key={shift}")
                match = "CORRECT!" if found_key == shift else "Wrong (text may be too short)"
                print(f"  {match}")

        else:
            print("  Invalid option.")
            continue

        input("\n  Press Enter to continue...")


if __name__ == '__main__':
    main()