from hashlib import md5
from itertools import count

PREFIX_LENGTH = 10


def digest(number):
    return md5(str(number).encode()).hexdigest()


if __name__ == "__main__":
    seen = {}
    for number in count():
        current = digest(number)
        prefix = current[:PREFIX_LENGTH]
        if prefix in seen:
            first = seen[prefix]
            print(f"Общий префикс {prefix} после {number + 1} попыток")
            print(f'MD5("{first}") = {digest(first)}')
            print(f'MD5("{number}") = {current}')
            break
        seen[prefix] = number
