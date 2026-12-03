from itertools import permutations
ans = 0
for val in set(permutations("ЗАПИСЬ")):
    val = "".join(val)
    if val[0] not in "Ь" and "ИЬ" not in val and "АЬ" not in val:
        ans +=1
print(ans)
