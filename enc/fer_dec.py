#!/bin/python3

from cryptography.fernet import Fernet

#here but the file path of the encrypted file that you encrypted it in fer.py
file = input("ENTER THE ENCRYPTED FILE TO DECRYPTED IT : ")

#here you put the key(password) from the keyfile that its generated from the fer.py programm
key = input("ENTER THE KEY THAT WOULD RETURN IT TO NORMAL : ")

f = Fernet(key)

try:
    with open(file, "rb") as d:
        data_read = d.read()
    dec = f.decrypt(data_read)
    with open(file, "wb") as fi:
        fi.write(dec)
        
    
    
except:
    print("invaild key")
    
    





