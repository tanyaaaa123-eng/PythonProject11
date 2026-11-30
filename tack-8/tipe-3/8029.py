from string import printable
from itertools import product
k = 0
cnt = 0
for s in product(printable[:15],repeat = 5):
    s = "".join(s)
    if s[0]!="0" and s.count("8")==1 and sum([s.count(i) for i in printable[10:15]]) >=2:
        k+=1
        c = 0
        for i in s:
             if int(i,15) >9:
                 c+=1
        if c >=2:
            cnt+=1
print(k,cnt)