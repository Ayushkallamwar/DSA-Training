def selectionSort(arr):
    n = len(arr)
    for i in range(n):
        min = i
        
        # Ascending Order
        for j in range(i + 1, n):
            if arr[j] < arr[min]:
                min = j

        temp = arr[i]
        arr[i] = arr[min]
        arr[min] = temp


        # # Descending Order
        # for j in range(i + 1, n):
        #     if arr[j] > arr[min]:
        #         min = j

        # temp = arr[i]
        # arr[i] = arr[min]
        # arr[min] = temp


if __name__ == "__main__":
    arr = [6,23,2,4,1,8,56,3]
    selectionSort(arr)
    print(arr)
    print(*arr)