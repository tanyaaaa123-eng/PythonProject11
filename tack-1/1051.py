from itertools import permutations
graf = "BH HF FD DC CE EA BA AH EG GF GC".split()
matrix = "567 348 278 27 168 15 134 235".split()
print(*range(1,10))
for line in permutations("ABCDEFGH"):
    if all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graf):
        print(*line)