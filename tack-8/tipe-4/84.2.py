from itertools import permutations
alph = "ЛЕВИОСА"
ans = 0
for val in set(permutations(alph)):
    val = "".join(val)
    if val[0] not in "ЕИОА" and val[3] not in "ЛВС":
        ans+=1
print(ans)
