def BinarySearch(arr,target):
    high = arr.index(6)
    print('high :',high)
    low= arr.index(0)
    print('Low :',low)

    mid = int(len(arr)//2)
    for i in arr:
        if arr[mid] == target:
            print('The number is found in :',mid+1)
        elif arr[mid] > target:
            high = arr[mid]-1
        elif arr[mid] < target:
            low = arr[mid]+1
    else:
        print('The number is not found')
    return mid
arr=[12,23,345,56,67,67,78]
arr.sort()
target=12
print(BinarySearch(arr,target))