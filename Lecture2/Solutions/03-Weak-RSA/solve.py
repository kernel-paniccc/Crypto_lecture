c = 941505305624422684683206673403336
n = 3596972037668710589808809968201589
e = 65537
from sympy import factorint

# from factordb.factordb import FactorDB

# f = FactorDB(n)
# f.connect()

# print(f.get_factor_list(), f.get_status())
factors = list(factorint(n).keys())
print(factors)

p = 59161528536358711
q = 60799173494277299

phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)
message = pow(c, d, n)

length = (message.bit_length() + 7) // 8
flag_body = message.to_bytes(length, "big").decode()

print(f"vsosh{{{flag_body}}}")
