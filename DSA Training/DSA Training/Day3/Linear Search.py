def linear_search(n,arr,target):
    flag = False

    for i in range(n):
        if  target == arr[i]:
            flag = True
            loc=i
            break
        else:
            pass
            

    if flag == True:
        print("Search is successfully and present at ",i)
    else:
        print("Search is unsuccessfully ")




if __name__ == '__main__':
    n = int(input("Enter Size: "))
    arr = []
    for i in range(n):
        arr.append(int(input()))
    target = int(input("Enter no which is to be search: "))
    linear_search(n,arr,target)