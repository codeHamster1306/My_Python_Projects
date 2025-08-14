alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
direction = input("Type \'encode\' to encode the message. Type \'decode\' to decode the message: ").lower()
text = input("Type ur message:").lower()
shift = int(input("Type the shift number: "))


def encrypt(original_text, shift_amount):
    cipher_text = ""
    for letter in original_text:
        shift_letter = (alphabet.index(letter) + shift_amount) % 26
        cipher_text += alphabet[shift_letter]
        print(cipher_text)


    print(cipher_text)


def decrypt(encrypted_text, shift_amount):
    original_text = ""
    for letter in encrypted_text:
        shift_back = (alphabet.index(letter) - shift_amount) % 26
        original_text += alphabet[shift_back]

    print(original_text)


if direction == 'encode':
    encrypt(text,shift)

elif direction == 'decode':
    decrypt(text,shift)

else:
    print("wrong input")

