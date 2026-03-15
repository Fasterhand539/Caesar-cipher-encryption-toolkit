# ============================================
# STEP 1: The simplest Caesar Cipher
# Problem: What happens when we go past 'Z'?
# ============================================

def encrypt_simple(text, shift):
    """Shift each letter by 'shift' positions."""
    result = ""

    for char in text:
        # Convert to number, add shift, convert back
        new_char = chr(ord(char) + shift)
        result += new_char

    return result

# Test it
print(encrypt_simple("HELLO", 3))  # KHOOR ✅
print(encrypt_simple("XYZ", 3))    # [\] ❌ — BROKEN!