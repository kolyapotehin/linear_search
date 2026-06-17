import random
random_list = [random.randint(1,1000) for i in range(100)]

def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1


print(linear_search(random_list, 64))
print(linear_search(random_list, 985))
print(linear_search(random_list, 142))