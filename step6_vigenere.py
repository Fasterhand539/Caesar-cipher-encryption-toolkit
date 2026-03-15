# ============================================
# STEP 6: The Vigenère Cipher
#
# Instead of one shift number, use a KEYWORD.
# Each letter of the keyword provides a different shift.
#
# Keyword: "KEY"  → shifts: [10, 4, 24]  (K=10, E=4, Y=24)
# Plaintext:  H  E  L  L  O  W  O  R  L  D
# Key:        K  E  Y  K  E  Y  K  E  Y  K   ← repeats!
# Shift:      10 4  24 10 4  24 10 4  24 10
# Ciphertext: R  I  J  V  S  U  Y  V  J  N
#
# Each position uses a DIFFERENT shift — much harder to break!
# ============================================

def vigenere_encrypt(plaintext, keyword):
    """Encrypt using the Vigenère cipher."""
    result = ""
    keyword = keyword.upper()
    key_index = 0  # Track position in keyword

    for char in plaintext:
        if char.isalpha():
            # Get the shift from the current keyword letter
            # 'A'=0, 'B'=1, ..., 'Z'=25
            shift = ord(keyword[key_index % len(keyword)]) - ord('A')

            base = ord('A') if char.isupper() else ord('a')
            position = ord(char) - base
            shifted = (position + shift) % 26
            result += chr(shifted + base)

            # Only advance keyword index for actual letters
            key_index += 1
        else:
            result += char

    return result

def vigenere_decrypt(ciphertext, keyword):
    """Decrypt using the Vigenère cipher."""
    result = ""
    keyword = keyword.upper()
    key_index = 0

    for char in ciphertext:
        if char.isalpha():
            shift = ord(keyword[key_index % len(keyword)]) - ord('A')

            base = ord('A') if char.isupper() else ord('a')
            position = ord(char) - base
            shifted = (position - shift) % 26  # Subtract to reverse
            result += chr(shifted + base)

            key_index += 1
        else:
            result += char

    return result

# --- Demo ---
message = "Attack at dawn! Bring reinforcements!"
keyword = "SECRET"

encrypted = vigenere_encrypt(message, keyword)
decrypted = vigenere_decrypt(encrypted, keyword)

print(f"Keyword:   {keyword}")
print(f"Original:  {message}")
print(f"Encrypted: {encrypted}")
print(f"Decrypted: {decrypted}")
print(f"Match:     {message == decrypted}")

# Show WHY this is stronger — same letter encrypts differently:
print(f"\nNotice: 'a' in 'Attack' encrypts differently each time")
print(f"  'A' (pos 0, key 'S', shift 18) → '{encrypted[0]}'")
print(f"  'a' (pos 3, key 'R', shift 17) → '{encrypted[3]}'")
print(f"  Same letter, different ciphertext! This defeats frequency analysis.")