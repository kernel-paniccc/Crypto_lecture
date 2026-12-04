from hashlib import md5
from random import Random

PREFIX_LENGTH = 3
GROUP_SIZE = 1000
TRIALS = 10


if __name__ == "__main__":
    rng = Random(42)
    collisions = 0
    for trial in range(TRIALS):
        seen = {}
        for number in range(GROUP_SIZE):
            message = f"{trial}-{number}-{rng.getrandbits(32)}"
            prefix = md5(message.encode()).hexdigest()[:PREFIX_LENGTH]
            if prefix in seen:
                if collisions == 0:
                    print(f"Пример пары: {seen[prefix]} и {message}")
                    print(f"Общий префикс MD5: {prefix}")
                collisions += 1
                break
            seen[prefix] = message

    print(f"Группы с коллизией: {collisions}/{TRIALS} ({collisions / TRIALS:.1%})")
