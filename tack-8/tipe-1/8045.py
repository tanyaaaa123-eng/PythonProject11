from itertools import *
alph = sorted("ГРАНИТ")
for p,s in enumerate(product(alph,repeat = 6),start = 1):
    s = "".join(s)
    if p%2!=0 and s[0]!="А" and s[0]!="Г" and s[0]!="И" and s.count("А")==1:
        print(p)
        break