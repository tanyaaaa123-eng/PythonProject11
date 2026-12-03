n = 10+27
from math import *
i = ceil(log2(n))
for l in range(1,1000):
    I = ceil(l*i/8)
    if I*3548>12*2**10:
        print(l)
        break