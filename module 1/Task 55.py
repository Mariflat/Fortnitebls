def encrypt(text):
    alphabets = (
        "АБВГҐДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯ",
        "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя",
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
        "abcdefghijklmnopqrstuvwxyz",
    )
    result = ""
    for char in text:
        replaced = char
        for alpha in alphabets:
            if char in alpha:
                index = alpha.index(char)
                mirror_index = len(alpha) - 1 - index
                replaced = alpha[mirror_index]
                break
        result = result + replaced
    return result
print(encrypt("Hello Привіт"))