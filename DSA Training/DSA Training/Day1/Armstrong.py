# Check No is Armstrong

no = int(input("Enter No:"))
sum = 0
save = no

count = 0
while no>0:
    no=no//10
    count=count+1
    
no = save

while no > 0:
    rem = no%10
    sum = sum + (rem**count)
    no = no//10


if sum == save:
    print("No is Armstrong")
else:
    print("No is not Armstrong")






# Print all the Armstrong no between 1 to 1000

for i in range(1,1001):
    num = i
    sum = 0
    save = num

    count = 0
    while num>0:
        num=num//10
        count=count+1
        
    num = save

    while num > 0:
        rem = num%10
        sum = sum + (rem**count)
        num = num//10


    if sum == save:
        print("No is Armstrong",i)
    
