def alphabets(c1: str, c2: str) -> None:
    for code in range(ord(c1), ord(c2)+1):
        print(chr(code), end=" ")
    