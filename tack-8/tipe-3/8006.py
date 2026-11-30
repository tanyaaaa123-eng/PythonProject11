from string import printable
from itertools import product
k = 0
for s in product(printable[:8],repeat = 5):
    s = "".join(s)
    if s[0]!="0" and s.count("6") == 1 :
        for i in printable[1:8:2]:
            s = s.replace(i,"*")
        if "*6" not in s and "6*" not in s :
            k+=1
print(k)


