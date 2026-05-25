def sum(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    else:
        return n + sum(n-1)
    

print(sum(5))
if __name__ == '__main__':
    n=int(input("Enter Number: "))
    res=sum(n)
    print("Sum of Number: ",res)