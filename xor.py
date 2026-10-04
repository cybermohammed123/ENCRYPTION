
import binascii

#THE FUNCTION THAT TURN THE MASSEGE INTO A HEX
def key(seckey):
    secret = seckey.encode()
    hexstr = binascii.hexlify(secret)
    key = int(hexstr, 16)

    print(f"key : {key}")
    return key

#THIS IS THE FUNCTION THAT GONNA ENCRYPT THE HEX WITH XOR KEY
def enc(mag, key):
    mag = mag.encode()
    hex2str = binascii.hexlify(mag)
    print(f"the hex value is {hex2str}")
    cipertext = int(hex2str, 16) ^ key

    print(f"cipertext is {cipertext}")
    return cipertext
#THIS IS HOW WE RETURN IT TO NORMAL
def dec(mag, key):
    xormsg = mag ^ key
    strtohex = format(xormsg, "x")

    print(f"the hex value {strtohex}")
    thelen_of_the_str = ('0' * (len(strtohex) % 2)) + strtohex
    plait = binascii.unhexlify(thelen_of_the_str)
    print(f"the plain text is {plait}")
    return plait


key1 = key("password123")
key2 = key("iloveyou")
cip = enc("python", key1)
pla = dec(cip, key1)
#IF YOU TRY TO DEC WITH DIFF KEY IT WILL NOT WORK
tryplain = dec(cip, key2)
