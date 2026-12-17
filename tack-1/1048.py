from itertools import *
graf = "АБ АВ ВЕ ЕК КД ДБ БВ ДГ ГЕ ГК".split()
matrix = "457 346 24 123 167 257 156".split()
print(*range(1,10))
for l in permutations("АБВГДЕК"):
    if all(str(l.index(i)+1) in matrix[l.index(j)] for i,j in graf):
        print(*l)