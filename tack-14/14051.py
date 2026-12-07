for x in range(1,27001):
    num = 3*27**9 + 2*27**6 + 27**3 - x
    c = 0
    while num:
        if num%27==0:
            c+=1
        num//=27
    if c==6:
        print(x)
        break
