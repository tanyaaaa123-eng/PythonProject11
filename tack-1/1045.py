from itertools import permutations
graf = "HD DA AC CB BH HF FE EG GC GA".split()
matrix = "368 34 126 27 67 135 458 17".split()
print(*range(1,10))
for line in permutations("ABCDEFGH"):
    if all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graf):
        print(*line)