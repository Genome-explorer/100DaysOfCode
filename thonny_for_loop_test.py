alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = "decode"
text = "ifmmp"
shift = 1

def casear(direction,text,shift):
    if direction == "decode":
# TODO-1: Create a function called 'decrypt()' that takes 'original_text' and 'shift_amount' as inputs.
        # TODO-2: Inside the 'decrypt()' function, shift each letter of the 'original_text' *backwards* in the alphabet
        #  by the shift amount and print the decrypted text.
            cipher_text = ""
            for letter in text:
                new_index = alphabet.index(letter) - shift
                if new_index > 25:
                    new_index = new_index - 26
                cipher_text += alphabet[new_index]
            print(f"Here is the decoded result: {cipher_text}")
    # TODO-3: Combine the 'encrypt()' and 'decrypt()' functions into one function called 'caesar()'.
    #  Use the value of the user chosen 'direction' variable to determine which functionality to use.
    if direction == "encode":
            cipher_text = ""
            for letter in text:
                new_index = alphabet.index(letter) + shift
                if new_index > 25:
                    new_index = new_index - 26
                cipher_text += alphabet[new_index]
            print(f"Here is the encoded result: {cipher_text}")

casear(direction,text,shift)
