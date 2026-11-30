from string import printable
from itertools import product
k = 0
for s in product(printable[:9],repeat = 5):
    s = "".join(s)
    if s[0] != "0" and s.count("0")==1 :
        for i in printable[1:9:2]:
            s = s.replace(i,"*")
        if "*0" not in s and "0*" not in s:
            k+=1
print(k)