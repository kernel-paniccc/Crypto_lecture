import base64


encoded = "xLTEjMWQxJjHrMS8x6THpMW8xaTDgMeUxbzGrMS4xrzFnMW8xITGiMa8xZTHkMW8xYzEoMOExpjFkMe0"

shifted = base64.b64decode(encoded).decode()
flag = "".join(chr(ord(char) >> 2) for char in shifted)

print(flag)
