from string import printable
from itertools import product
ans = 0
for v in product(printable[:9],repeat = 5):
    v = "".join(v)
    c=0
    if v[0]!="0" and v.count("5")==1:
        for i in range(len(v)-1):
            if v[i]!=v[i+1]:
                c+=1
        if c==4:
            ans+=1
print(ans)
######## for else
c1 = 0
for i in range(len(v)-1):
    if v[i]==v[i+1]:
        break
    else:
        c1+=1

