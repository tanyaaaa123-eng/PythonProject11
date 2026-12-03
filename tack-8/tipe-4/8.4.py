from itertools import permutations
alph = "ВОРОТА"
ans = 0
for val in set(permutations(alph, r=6)):
    val = "".join(val)
    for i in "АО":
        val = val.replace(i,"*")
    if "**" not in val:
        ans+=1
print(ans)
