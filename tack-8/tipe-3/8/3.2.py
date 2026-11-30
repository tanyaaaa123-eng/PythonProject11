from itertools import product
k = 0
for s in product("МОЛЬ", repeat = 5):
    s = "".join(s)
    if "ОЬ" not in s and s[0]!="Ь" and "ЬЬ" not in s:
        k +=1
print(k)