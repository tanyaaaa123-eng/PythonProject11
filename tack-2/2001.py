print("x y z w")
for x in 0,1:
    for y in 0,1:
        for z in 0,1:
            for w in 0,1:
                F = (x<=y) or not(w<=z)
                if not F:
                    print(x,y,z,w)
