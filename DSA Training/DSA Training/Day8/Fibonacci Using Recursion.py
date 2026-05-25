def fibo(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibo(n - 1) + fibo(n - 2)


if __name__ == '__main__':
    n = int(input("Enter number of terms: "))

    for x in range(n):
        print(fibo(x), end=" ")