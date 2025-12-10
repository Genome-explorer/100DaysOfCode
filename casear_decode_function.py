### Contains list of letters
letter_list = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z','a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
### Contains list of numbers for shift
shift_number_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99]

## Example message
message = "dguv"
shift_number = 2
unscrambled_message = ''
decrypt = []
### Original_index number position of letters from message in letter_list
original_index = []
###  New index number position after decryption
new_index = []
symbol_or_space = []

def decode_message(message,shift_number):
    ### Identifies letter position in list and shifts position
    ## by user specified shift and puts value into a list
    for x in message:
        if x not in letter_list :
            new_index.append(x)
            symbol_or_space.append(x)
            continue
        ## Finds position of b in letter list
        if x in letter_list:
        ### Store index original index
            index = letter_list.index(x)
            original_index.append(index)
        ## Add shift number to each letter index
            decrypt_shift = index - shift_number
            new_index.append(decrypt_shift)
    ### Selecting the new letters based on the shift number position
    ## and then placing them in a list as output
    for x in new_index:
        if x in symbol_or_space:
            decrypt.append(x)
            continue
        ## Store letter in list in encrypt list
        decrypt_position_letter = letter_list[x]
        ### Add the letter to encryption list
        decrypt.append(decrypt_position_letter)
        ### Convert list into string
    ### Cast to string output encrypted message
    unscrambled_message = ''.join(decrypt)
    print(unscrambled_message)
    ### Reset list and string for the next try by user
    decrypt.clear()
    original_index.clear()
    new_index.clear()
    symbol_or_space.clear()
    unscrambled_message = None
#decode_message('jk!',2)


