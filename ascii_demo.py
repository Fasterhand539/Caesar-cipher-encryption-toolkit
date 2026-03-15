# ord() → character TO number
print(ord('A'))   # 65
print(ord('Z'))   # 90
print(ord('a'))   # 97
print(ord('z'))   # 122

# chr() → number TO character
print(chr(65))    # 'A'
print(chr(72))    # 'H'
print(chr(97))    # 'a'

# This is how shifting works at the number level:
# 'H' (72) + 3 = 75 → 'K'
print(chr(ord('H') + 3))  # 'K'