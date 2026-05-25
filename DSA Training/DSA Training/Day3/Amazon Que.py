n = int(input("Enter No: "))
arr = list(map(int, input().split()))

ans = []

for i in range(len(arr)):
    found = -1
    
    for j in range(i + 1, len(arr)):
        if arr[j] > arr[i]:
            found = arr[j]
            break
    
    ans.append(found)

print(*ans)