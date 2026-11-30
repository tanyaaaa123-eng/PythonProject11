from itertools import product
k =0
for s in product("БЕРСК", repeat = 5):
    s = "".join(s)
    k+=1
print(k)
print(78125+15625+3125)
