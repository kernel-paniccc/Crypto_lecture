import base64


emoji = "🙙😳🙬🙩🙚🙘🙊😷🙤🙗😴🙸🙙🙺🙂🙫🙍😱😸🙸🙎🙖😹🙪🙣🙪🙆🙵🙎🙪🙎😹"

encoded = "".join(chr(ord(char) - 0x1F600) for char in emoji)
flag = base64.b64decode(encoded).decode()

print(flag)
