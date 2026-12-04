#!/usr/bin/env python3
import random
from Crypto.Util.number import getPrime


def main():
    with open("flag.txt", "rb") as flag_file:
        flag = flag_file.read().strip()

    m = random.randint(2**50, 2**51)
    a = getPrime(100) % m
    b = getPrime(100) % m

    cipher = [int((a * x + b) % m) for x in flag]

    print(f"cipher = {cipher}")
    print(f"m = {m}")


if __name__ == "__main__":
    main()

