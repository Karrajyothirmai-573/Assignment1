def encrypt(text,key):
    result=""
    for char in text:
        if char.isalpha():
            base=ord('A')if char.isupper()else ord('a')
            result += chr((ord(char) - base + key) % 26 + base)
        else:
            result += char   # keep spaces & special characters

    return result
msg = input("Enter message: ")
key = int(input("Enter key: "))

encrypted = encrypt(msg, key)
print("Encrypted Message:", encrypted)