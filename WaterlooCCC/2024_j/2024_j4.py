alex = input()
keys = input()

sp = False
alex_s = ""
alex_q = ""
silly = ""

if len(alex) != len(keys):
    diff = len(alex)-len(keys)
    sp = True
    print(diff)
if not sp:
    for i in range(len(alex)):
        x = alex[i]
        y = keys[i]
        if x != y:
            alex_s = x
            silly = y
            break

elif sp:
    for i in range(len(alex)-1, 1, -1):
        if alex[i] != keys[i-diff] and alex[i-1] == keys[i-diff]:
            alex_q = alex[i]
            break

    if alex_q=="":
        alex_q = alex[0]
    for i in range(len(alex)-1, 0, -1):
            if alex[i] == alex_q:
                diff-=1
                keys = keys[:i]+"_"+keys[i:]
                continue

            if (alex[i] != keys[i-diff]) and (alex[i+-1] == keys[i-1-diff]):
                alex_s = alex[i]
                silly = keys[i-diff]
                break
    if not alex_s:
        alex_s = alex[0]
        silly = keys[0]
print(keys)

print(alex_s + " " +silly)
if not sp:
    print("-")
else:
    print(alex_q)










