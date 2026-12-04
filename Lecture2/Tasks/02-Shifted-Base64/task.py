import base64

flag = "MCTF{...}"
shifted = "".join(chr(ord(char) << 2) for char in flag)

print(base64.b64encode(shifted.encode()))

