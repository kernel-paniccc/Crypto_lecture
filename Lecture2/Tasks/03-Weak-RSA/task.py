from Crypto.Util.number import bytes_to_long, getPrime


def main():
    with open("flag.txt", "rb") as flag_file:
        flag = flag_file.read().strip()

    flag = flag.strip(b"vsosh{")
    flag = flag.strip(b"}")

    e = 65537
    message = bytes_to_long(flag)

    while True:
        p = getPrime(56)
        q = getPrime(56)
        n = p * q

        if n > message:
            break

    c = pow(message, e, n)

    print(f"c = {c}")
    print(f"n = {n}")
    print(f"e = {e}")


if __name__ == "__main__":
    main()

