n = int(input("Enter size:"))
print("Enter list element:")
arr=[]
sum=0
for i in range(n):
    ele=int(input("Enter element:"))
    arr.append(ele)
    # sum = sum + ele

for i in range(len(arr)):
    sum=sum+arr[i]
    
print("Sum of Elements",sum)

