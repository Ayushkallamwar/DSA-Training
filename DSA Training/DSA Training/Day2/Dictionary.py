d = {}
d[100]="ashish"
d[200]="Prashant"
d[300]="Sandip"
print(d)



rec={}
n=int(input("Enter Number of Student: "))
for i in range(n):
    name=input("Enter Name: ")
    per=float(input("Enter perc: "))
    rec[name]=per

print(rec)
for x in rec:
    print(x,"\t",rec[x])

