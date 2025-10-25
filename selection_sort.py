def selection_sort(array):

    n = len(array)
    
    for i in range(n - 1):
        min_idex = i
        
        for j in range(i + 1, n):

            if array[j] < array[min_idex]:
                min_idex = j

        array[i], array[min_idex] = array[min_idex], array[i]
        
    return array


data = [64, 25, 12, 22, 11]

print(data)
sorted_list = selection_sort(data)

print(sorted_list)