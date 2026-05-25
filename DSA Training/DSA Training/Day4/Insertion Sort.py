# Insertion Sort: Ascending Order
arr = [5,2,17,3,4,9,15,1]

for i in range(1,len(arr)):
    current = arr[i]
    pos = i
    while current<arr[pos-1] and pos>0:
        arr[pos] = arr[pos-1]
        pos = pos-1
    arr[pos] = current
print(arr)
print(*arr)




# Insertion Sort: Decending Order
arr = [14,2,52,3,44,29,10,33]

for i in range(1,len(arr)):
    current = arr[i]
    pos = i
    while current>arr[pos-1] and pos>0:
        arr[pos] = arr[pos-1]
        pos = pos-1
    arr[pos] = current
print(arr)
print(*arr)




