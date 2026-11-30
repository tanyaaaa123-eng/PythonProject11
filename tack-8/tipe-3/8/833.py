for p in range(int(max("R4T3NK4"),36)+1,3637):
    for s in range(int(max("BO"),36) +1 -2, 35):
        num = int("R4",p-1) + int("BO", s + 2) + int("T3NK4",p)
        if num== 23593399:
            print(p*s)
test = "R4T3NK4"
print(int(max(test),36))