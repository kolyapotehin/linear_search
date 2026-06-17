def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1
    

arr = [1,4,8,44,22]
key = 2

print(linear_search(arr, key))