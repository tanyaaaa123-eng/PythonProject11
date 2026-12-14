with open(r"24204.txt") as f :
    data = f.readline()
data = data.split("W")
ans = 10**10
for i in range(1,len(data)-88-1):
    line = "W" +"W".join(data[i:i+89]) + "W"
    cnt_2025 = line.count("2025")
    if cnt_2025 >= 110 and line.count("W")==90:
        ans = min(ans, len(line))
    elif len(line)< ans :
        prev = line[i-1]
        next = line[i+89]
        if line.count("2025") + prev.count("2025") >= 110:
            110-cnt_2025
            pos_2025 = [ i for i in range(len(prev)-3) if prev[i:i+4]]=="2025"]
        if cnt_2025 + next.count("2025") >=110:
        if cnt_2025 + prev.count("2025") + next.count("2025")>=110:


print(ans)

