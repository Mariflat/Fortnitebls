alphabet = " abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVMXYZ"

message = open("EncText.txt")
message = message.read()
print(message)
key = int(input("Make a key: "))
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
with open("EncText.txt", "w") as f:
    f.write(encrypt(message, key))