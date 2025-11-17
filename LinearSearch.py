def LinearSearch():
    print("-------------Linear Search---------------")
    print('-----------------------------------------')
    x= int(input('Enter number of element array:'))
    arr=[]
    print('Now enter the elements one by one:')
    for i in range(x):
        num = int(input(f'The number {i+1} is:'))
        arr.append(num)
    arr.sort()
    print(arr)
    target = int(input('Enter the target number:'))
    flag=0
    for i in range(x):
        if arr[i] == target:
            print('The number is found in :',i+1)
            flag=1
            break
    else:
        print('Number not found')









LinearSearch()