from itertools import *
ans = 0
for val in set(permutations("ХОЧУ В ВУЗ")):
    val = "".join(val)
    if " У" not in val and val[0] != "У" and val[-1] != " " and val[0] != " " and "  " not in val:
        ans+=1
print(ans -1)
