from itertools import product
alh = sorted("ЦВЕТОК")
c = 0 
for pos,val in enumerate(product(alh,repeat = 6),start=1):
    val = "".join(val)
    if pos%2!=0 and val.count("В")==0 and val.count("Е")==0 and val.count("К")==0 and val.count("Т")==2 and val.count("Ц")==1:
        c+=1
print(c)
