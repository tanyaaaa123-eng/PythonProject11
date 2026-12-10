from string import printable
ans = []
def convert(num,sys):
    r = ""
    while num:
        r+=printable[num%sys]
        num//=sys
    return r[::-1] if r else "0"
for n in range(1,10000):
    R = convert(n,3)
    if n%3==0:
        R = "1" + R + "02"
    else:
        R = R + convert(n%3*4,3)
    R = int(R,3)
    if n in [6,12]:
        print(R)
    if R<199:
        ans.append((n,R))
print(max(ans))


