import math, random, re
from collections import Counter
from pathlib import Path

ALPHABET = "абвгдежзийклмнопрстуфхцчшщъыьэюя"
FREQ = "оеаинтсрвлкмдпуяыьгзбчйхжшюцщэфъ"
RE = re.compile("[а-яё]+")

CIPHERTEXT = "ЮЗЕСРЙЭЩФУ ЭРЙБВГШВХЗ ВЭТЭЩЙБТЬГ ПРУТЭДЭТЦЭ РОРАЩСРЬЯР ЬРАКТХРХАЩЮФЦРМЭРЭЩЖ ЮЩЬДОТЭВЩЗ ДЭКЦВЭЩХАР ЬПМТЭВВБТЮ ПЬЭЩБШЩЬРО РГЬРЗТЬВПЭТХАТЮЖРЙБТ ЭЭКЦВЬАФБЩ ЦВХРЯАВХЬР ЗРОВВГУВЬЩ ЗВГДАЩСРЬК ЩЗДСТАЬЩВХРАЬЩВЖЗРМТ ЭЭКТВЦВЯРЭ ШТХШВВРГЬЩ ЮЩЗВГДЩЯЬФ ЩЗДЭКЦВХРЬ РЦФУЬРЮЯАВ ХЬРЗРОВВЭТ ХАРВГИРБВЗ РЭВЯЩЯВИГФ ЫТГЬЮТЭЭКИ ВЖЦТЭТЭВЙ"

def letters_only(t):
    return "".join(RE.findall(t.lower().replace("ё", "е")))

corpus = letters_only("".join(
    p.read_text(encoding="utf-8", errors="ignore")
    for p in Path(".").rglob("*.txt") if p.is_file()
))
if len(corpus) < 10000:
    raise SystemExit("корпус мал — рядом нужен war.txt")


N = 4
counts = Counter(corpus[i:i + N] for i in range(len(corpus) - N + 1))
total = sum(counts.values())
scores = {g: math.log10(c / total) for g, c in counts.items()}
floor = math.log10(0.05 / total)

def score(text):
    return sum(scores.get(text[i:i + N], floor) for i in range(len(text) - N + 1))


text = letters_only(CIPHERTEXT)
letters = sorted(set(text))
idx = {l: i for i, l in enumerate(letters)}
encoded = [idx[l] for l in text]
by_freq = [l for l, _ in Counter(text).most_common()]
mapping = dict(zip(by_freq, FREQ))
unused = iter(l for l in ALPHABET if l not in mapping.values())
key = [mapping[l] if l in mapping else next(unused) for l in letters] + list(unused)

def decode(key):
    return "".join(key[i] for i in encoded)

best_key, best = list(key), -1e18
rng = random.Random(1)
for restart in range(20):
    k = key.copy()
    if restart:
        rng.shuffle(k)
    cur = score(decode(k))
    T = 16.0
    local_key, local = k.copy(), cur
    for _ in range(80000):
        a, b = rng.sample(range(len(ALPHABET)), 2)
        k[a], k[b] = k[b], k[a]
        c = score(decode(k))
        if c > cur or rng.random() < math.exp((c - cur) / T):
            cur = c
        else:
            k[a], k[b] = k[b], k[a]
        T = max(T * 0.9999, 0.2)
        if cur > local:
            local, local_key = cur, k.copy()
    if local > best:
        best, best_key = local, local_key

mapping = dict(zip(letters, best_key[:len(letters)]))
out = []
for ch in CIPHERTEXT:
    p = mapping.get(ch.lower().replace("ё", "е"))
    out.append(p.upper() if ch.isupper() else p) if p is not None else out.append(ch)
print("".join(out))
print()
print("Ключ:", " ".join(f"{a.upper()}→{b.upper()}" for a, b in sorted(mapping.items())))