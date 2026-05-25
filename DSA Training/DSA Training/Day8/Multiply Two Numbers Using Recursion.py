def multiply(x,y):
    if x==1:
        return y
    elif y==1:
        return x
    elif x==0 or y==0:
        return 0
    else:
        return x + multiply(x, y-1)


if __name__ == '__main__':
    x=int(input("Enter 1st Number: "))
    y=int(input("Enter 2st Number: "))
    res=multiply(x,y)
    print("Multiplication Of Numbesr: ",res)
