# ============================================
# STEP 4: Brute Force Attack
# There are only 25 possible keys (shifts 1-25).
# An attacker can just TRY ALL OF THEM.
# ============================================

def brute_force_attack(ciphertext):
    """Try every possible shift and print all results."""
    print(f"🔓 Brute force attacking: '{ciphertext}'")
    print(f"   Trying all 25 possible keys...\n")

    for shift in range(1, 26):
        # Try decrypting with this shift
        attempt = ""
        for char in ciphertext:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                position = ord(char) - base
                shifted = (position - shift) % 26
                attempt += chr(shifted + base)
            else:
                attempt += char

        print(f"   Key {shift:2d}: {attempt}")

    print(f"\n   💡 One of the 25 lines above is the original message!")
    print(f"   A human can spot it instantly. A computer can too (frequency analysis).")

# Encrypted message (you don't know the key!)
stolen_message = "Wkh sdvvzrug lv vxqiorzhu"

brute_force_attack(stolen_message)
# You'll see "The password is sunflower" at key=3