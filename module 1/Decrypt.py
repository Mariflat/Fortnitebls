alphabet = " abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVMXYZ"

message = open("EncText.txt")
message = message.read()
print(message)
key = int(input("key:"))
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
decMes = decrypt(message, key)
print(decMes)