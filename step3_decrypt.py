# ============================================
# STEP 3: Decryption is just encryption in reverse
# If encrypting shifts FORWARD by 3,
# decrypting shifts BACKWARD by 3 (or forward by 23)
# ============================================

def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            position = ord(char) - base
            shifted = (position + shift) % 26
            result += chr(shifted + base)
        else:
            result += char
    return result

def decrypt(text, shift):
    # Decryption = encryption with NEGATIVE shift
    # shift of 3 forward = shift of -3 backward
    # In modular arithmetic: -3 % 26 = 23 (same thing!)
    return encrypt(text, -shift)

# --- Full demo ---
original = "Meet me at the library at midnight!"
key = 7

encrypted = encrypt(original, key)
decrypted = decrypt(encrypted, key)

print(f"Original:  {original}")
print(f"Encrypted: {encrypted}")
print(f"Decrypted: {decrypted}")
print(f"Match: {original == decrypted}")  # True ✅