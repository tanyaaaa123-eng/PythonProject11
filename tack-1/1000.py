from itertools import permutations
graf = "АБ БВ ВЖ ЖГ ГД ДЕ ЕБ ЖВ ЖД ЖЕ ЖБ".split()
matrix = "47 46 6 12567 467 2345 145".split()
print(*range(1,10))
for line in permutations("АБВГДЕЖ"):
    if all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graf):
        print(*line)