# ============================================
# STEP 5: Frequency Analysis
#
# In English, some letters appear MORE OFTEN than others:
#   E (12.7%), T (9.1%), A (8.2%), O (7.5%), I (7.0%) ...
#
# If we count letters in the ciphertext, the MOST COMMON
# letter is probably 'E' in disguise. The distance between
# them reveals the key!
# ============================================

from collections import Counter

# Average English letter frequencies (percentage)
ENGLISH_FREQ = {
    'a': 8.2, 'b': 1.5, 'c': 2.8, 'd': 4.3, 'e': 12.7, 'f': 2.2,
    'g': 2.0, 'h': 6.1, 'i': 7.0, 'j': 0.15, 'k': 0.77, 'l': 4.0,
    'm': 2.4, 'n': 6.7, 'o': 7.5, 'p': 1.9, 'q': 0.095, 'r': 6.0,
    's': 6.3, 't': 9.1, 'u': 2.8, 'v': 0.98, 'w': 2.4, 'x': 0.15,
    'y': 2.0, 'z': 0.074
}

def frequency_analysis_attack(ciphertext):
    """Use letter frequency to automatically guess the key."""

    # Count only alphabetic characters (lowercase)
    letters_only = [c.lower() for c in ciphertext if c.isalpha()]
    total = len(letters_only)

    if total == 0:
        print("No letters to analyze!")
        return

    # Count frequency of each letter in ciphertext
    counts = Counter(letters_only)

    # Calculate frequency percentage for each letter
    cipher_freq = {}
    for letter in 'abcdefghijklmnopqrstuvwxyz':
        cipher_freq[letter] = (counts.get(letter, 0) / total) * 100

    # Try each possible shift and calculate how well it matches English
    best_shift = 0
    best_score = float('inf')  # Lower score = better match

    for shift in range(26):
        score = 0
        for i in range(26):
            # What letter in ciphertext corresponds to this English letter?
            cipher_letter = chr((i + shift) % 26 + ord('a'))
            # Chi-squared-like comparison
            expected = ENGLISH_FREQ[chr(i + ord('a'))]
            observed = cipher_freq[cipher_letter]
            score += (observed - expected) ** 2 / (expected + 0.01)

        if score < best_score:
            best_score = score
            best_shift = shift

    # Decrypt with the best guess
    print(f"🧠 Frequency Analysis Results:")
    print(f"   Most likely key: {best_shift}")

    # Show the decrypted result
    result = ""
    for char in ciphertext:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            position = ord(char) - base
            shifted = (position - best_shift) % 26
            result += chr(shifted + base)
        else:
            result += char

    print(f"   Decrypted: {result}")
    return best_shift

# --- Test with a longer encrypted message ---
from step3_decrypt import encrypt

original = ("Security is not a product but a process. "
            "It is not a technology problem but a people problem. "
            "And it is never solved but always managed.")
key = 17
encrypted = encrypt(original, key)

print(f"Ciphertext: {encrypted}\n")
frequency_analysis_attack(encrypted)  # Should find key = 17!