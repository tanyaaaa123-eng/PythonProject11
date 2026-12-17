from string import printable
from itertools import product
for l in product(printable[:7],repeat = 5):
    l = "".join(l)
    if l.count("6")==1 and l[0]!= "0":
        for i in l:
            s_n = sum(map(int,i)) if i in printable[1:7:2]
            s_h = sum(map(int,i)) if i in printable[:7:2]