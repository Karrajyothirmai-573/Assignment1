def decrypt(text,key):
    result=""
    for char in text:
        if char.isalpha():
            base=ord('A')if char.isupper()else ord('a')
            result += chr((ord(char) - base - key) % 26 + base)
        else:
            result += char   # keep spaces & special characters

    return result
encrypted_msg = input("Enter encrypted message: ")
key = int(input("Enter key: "))

decrypted = decrypt(encrypted_msg, key)
print("Decrypted Message:", decrypted)