def sort_selection(data):
    length = len(data)
    for a in range(length - 1):
        smallest_index = a
        for b in range(a + 1, length):
            if data[b] < data[smallest_index]:
                smallest_index = b
        data[a], data[smallest_index] = data[smallest_index], data[a]

    return data


values = [64, 25, 12, 22, 11]
ordered_values = sort_selection(values)
print("Sorted list:", ordered_values)
