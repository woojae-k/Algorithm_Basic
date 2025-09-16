l = [input().split() for _ in range(20)]
a = 0
b = 0


for _ in range(20):
    mark=float(l[_][1])
    grade=l[_][2]
    if grade != "P":
        b += mark
        if grade == "A+":
            a += mark*4.5
        elif grade == "A0":
            a += mark*4.0
        elif grade == "B+":
            a += mark*3.5 
        elif grade == "B0":
            a += mark*3.0  
        elif grade == "C+":
            a += mark*2.5 
        elif grade == "C0":
            a += mark*2.0  
        elif grade == "D+":
            a += mark*1.5  
        elif grade == "D0":
            a += mark*1.0

print(f"{a/b:0.6f}")      

    
