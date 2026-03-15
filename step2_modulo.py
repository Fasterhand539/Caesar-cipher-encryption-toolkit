# ============================================
# STEP 2: Fix the wrapping problem
# KEY CONCEPT: The modulo operator (%)
# ============================================

# First, let's understand modulo:
# Modulo gives you the REMAINDER after division
#
#   7 % 26 = 7    (7 ÷ 26 = 0 remainder 7)
#   26 % 26 = 0   (26 ÷ 26 = 1 remainder 0)  ← wraps back to 0!
#   27 % 26 = 1   (27 ÷ 26 = 1 remainder 1)  ← wraps to 1!
#   29 % 26 = 3   (29 ÷ 26 = 1 remainder 3)  ← wraps to 3!
#
# Think of a CLOCK: after 12 comes 1 (not 13).
# That's modulo 12 in real life!

# The alphabet is a "clock" with 26 positions:
#   A=0, B=1, C=2, ... Z=25, then back to A=0

def encrypt_v2(text, shift):
    result = ""

    for char in text:
        if char.isupper():
            # Step-by-step for 'X' with shift=3:
            # 1. ord('X') = 88
            # 2. 88 - 65 = 23        (position in alphabet: X is the 23rd letter, 0-indexed)
            # 3. 23 + 3 = 26         (shifted position)
            # 4. 26 % 26 = 0         (wrap around! 0 = 'A')
            # 5. 0 + 65 = 65         (convert back to ASCII)
            # 6. chr(65) = 'A'       ✅ X → A
            position = ord(char) - ord('A')       # Step 2: get 0-25 position
            shifted = (position + shift) % 26     # Step 3-4: shift + wrap
            new_char = chr(shifted + ord('A'))     # Step 5-6: back to character
            result += new_char

        elif char.islower():
            # Same logic, but using 'a' (97) as the base
            position = ord(char) - ord('a')
            shifted = (position + shift) % 26
            new_char = chr(shifted + ord('a'))
            result += new_char

        else:
            # Not a letter (space, number, punctuation) — keep it unchanged
            result += char

    return result

# Test it
print(encrypt_v2("HELLO", 3))      # KHOOR ✅
print(encrypt_v2("XYZ", 3))        # ABC ✅ (wrapping works!)
print(encrypt_v2("Hello World!", 3)) # Khoor Zruog! ✅ (mixed case + symbols)