def caesar_encrypt(plaintext, key):
    ciphertext = ""
    for char in plaintext:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            char_position = ord(char) - start
            new_position = (char_position + key) % 26
            new_char = chr(start + new_position)
            ciphertext += new_char
        else:
            ciphertext += char
    return ciphertext

plaintext = "NguyenHoang"
k = 7

encrypted_text = caesar_encrypt(plaintext, k)

print(f"Bản rõ (Plaintext): {plaintext}")
print(f"Khóa (Key): {k}")
print(f"Bản mã (Ciphertext): {encrypted_text}")