alphabet = " abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVMXYZ"

#Variables:
key = 4 #Key!!!
message = "Hello my name is Max" #Our message!!!

def encrypt(text, k):
    encM = ""
    currL = 0
    ln = len(alphabet)
    for i in text:
        currL = alphabet.index(i)+k
        if ln < currL:
            currL = currL % ln
        #print(currL)
        encM += alphabet[currL]
    return encM #"hello"

def decrypt(text, k):
    encM = ""
    currL = 0
    ln = len(alphabet)
    for i in text:
        currL = alphabet.index(i)-k
        if ln > currL:
            currL = currL % ln
        encM += alphabet[currL]
    return encM #"hello"

#print(encrypt(message, key))
#print(decrypt(encrypt(message, key), key))
enc.write(encrypt(message, key))
dec.write(open)