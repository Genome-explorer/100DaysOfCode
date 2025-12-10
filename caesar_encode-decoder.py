### Importing encryption function from encryption python module
from caesar_encoder_function import casear_encrytpion
### Import decryption function from decryption python module
from casear_decode_function import decode_message

### Display text image of encoder
print(r'''_________                               _________ .__       .__                  
\_   ___ \  ____   ___________ _______  \_   ___ \|__|_____ |  |__   ___________ 
/    \  \/_/ __ \ /  ___/\__  \\_  __ \ /    \  \/|  \____ \|  |  \_/ __ \_  __ \
\     \___\  ___/ \___ \  / __ \|  | \/ \     \___|  |  |_> >   Y  \  ___/|  | \/
 \______  /\___  >____  >(____  /__|     \______  /__|   __/|___|  /\___  >__|   
        \/     \/     \/      \/                \/   |__|        \/     \/       ''')

## 1 User is ready to encode or decode a message
ready_to_encrpyt_decrpyt = True
## 2 Program will encode or decode a message as long as the user
## is willing
while ready_to_encrpyt_decrpyt == True:
    ### 1 Ask to encode or decode message
    decision = input("Type 'encode' to encrypt, type 'decode' to decrypt: ").lower()
    ### 2 Conditional statement to encode or decode
    ### 3 Encrpytion route
    if decision == "encode":
        message = input("Type your message (no spaces in between): \n").lower()
        shift_number = int(input("Type the shift number: \n"))
        ## Calls the encryption function from python casear letter
        ## document
        casear_encrytpion(message,shift_number)
        ## Ask user if they want to go again
        another_try = input("Type 'yes' if you want to go again. Otherwise type 'no'. ")
        if another_try == "yes":
            ready_to_encrpyt_decrpyt = True
        else:
            ready_to_encrpyt_decrpyt = False
    ### 4 Decryption route
    if decision == "decode":
        message = input("Type your message (no spaces in between): \n").lower()
        shift_number = int(input("Type the shift number: \n"))
        ## Calls the encryption function from python casear letter
        ## document
        decode_message(message,shift_number)
        another_try = input("Type 'yes' if you want to go again. Otherwise type 'no'. ")
        ## Ask user if they want to go again
        if another_try == "yes":
            ready_to_encrpyt_decrpyt = True
        else:
            ready_to_encrpyt_decrpyt = False

    elif decision !="encode" and decision != "decode":
        print("User choose 'encode' or 'decode'!")
