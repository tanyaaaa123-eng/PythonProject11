m = 10+52+963
from math import *
ans = []
i = ceil(log2(m))
for l in range(1,10000):
    I = ceil(i*l/8)
    if I *2000<= 693*2**10:
        ans.append(l)
print(max(ans))
