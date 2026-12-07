from itertools import permutations
graf = "DE EF FG GA AC BC BD DC EC FC GC".split()
matrix = "234567 17 157 156 134 14 123".split()
print(*range(1,10))
for line in permutations("ABCDEFG"):
    if all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graf):
        print(*line)