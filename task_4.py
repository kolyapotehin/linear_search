import random
import timeit

random_list = [random.randint(1,1000) for i in range(100)]

def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1


sizes = [10, 100, 1000]
for size in sizes:
    arr = [random.randint(1,1000) for i in range(size)]
    key = 154
    total_time = timeit.timeit(lambda: linear_search(arr, key), number = 100)
    average_time = total_time/100
    print(f'Среднее время линейного поиска списка длинной {size} - {average_time}')