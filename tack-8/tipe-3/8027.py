from itertools import product
from string import printable
k = 0
for s in product(printable[:8],repeat = 5):
    s = "".join(s)
    if s[0]!= "0" and  int(s[0]) %2 == 0 and s[-1]!= "2" and s[-1] != "6" and s.count("7") <= 2:
        k+=1
print(k)
