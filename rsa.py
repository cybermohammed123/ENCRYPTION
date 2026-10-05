#!/bin/python3

from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
#--------------------------------------------------------------------------
private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
pup_key = private_key.public_key()

massegee = b"i love you"
encrypt_mass = pup_key.encrypt(massegee,
                               padding.OAEP(
                                   mgf = padding.MGF1(algorithm=hashes.SHA256()),
                                   algorithm=hashes.SHA256(),
                                   label=None
                                   
                               ))
    
print(f"the new ciper text is {encrypt_mass}")
#---------------------------------------------------------------------

#--------------------------------------------------------------------
plain_text = private_key.decrypt(encrypt_mass,
                               padding.OAEP(
                                   mgf = padding.MGF1(algorithm=hashes.SHA256()),
                                   algorithm=hashes.SHA256(),
                                   label=None
                                   
                               ))

print(f"the original massege is {plain_text.decode()}")
