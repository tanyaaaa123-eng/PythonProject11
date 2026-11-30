from string import printable
from itertools import product
k = 0
for s in product(printable[:9],repeat = 5):
    s = "".join(s)
    if s[0]!="0" and int(s[0])%2==0 and s[-1] not in "18" and s.count("3") <=1:
        k +=1
print(k)