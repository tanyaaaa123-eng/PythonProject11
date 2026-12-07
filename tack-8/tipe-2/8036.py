from itertools import product
c =0
for val in product("ДГИАШЕ",repeat = 5):
    val = "".join(val)
    if "ИАЭ" not in val[0] and "ДГШ" not in val[4]:
        c+=1
print(c)
