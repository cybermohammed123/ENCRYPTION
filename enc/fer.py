#!/bin/python3

from cryptography.fernet import Fernet

key = Fernet.generate_key()
#here is the file that gonna contain the key to both encrypt and decrypt the file that you choose so make sure that is in a save place 
with open("keyfile.txt", "wb") as net:
    net.write(key)
    
open("keyfile.txt", "rb").read()

#enter a path of a file thaat you want to encrypt
file = input("ENTER A FILE PATH TO ENCRYPT :")
f = Fernet(key)

with open(file, "rb") as q:
    read_data = q.read()
    
encrypt_file = f.encrypt(read_data)
with open(file, "wb") as file:
    file.write(encrypt_file)
    

    
