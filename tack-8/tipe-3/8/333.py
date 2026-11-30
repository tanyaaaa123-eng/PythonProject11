from string import printable
for x in printable[1:35]:
    num = int(f"6{x}qr{x}",35) + int(f"{x}59sh",35) + int(f"ph{x}69yw",35)
    ans  =[]
    for i in set(str(num)):
         ans.append([str(num).count(i),i])
    digit = int(max(str(num), key=lambda x: (str(num).count(i),int(x))))
    if num % digit **2==0:
        print(num// digit**2)

