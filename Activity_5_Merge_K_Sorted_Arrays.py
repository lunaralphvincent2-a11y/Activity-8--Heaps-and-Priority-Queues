import heapq


def merge_arrays(arrays):
    heap = []
    result = []
    for array_index, array in enumerate(arrays):
        if array:
            heapq.heappush(heap, (array[0], array_index, 0))
    while heap:
        value, array_index, element_index = heapq.heappop(heap)
        result.append(value)
        next_index = element_index + 1
        if next_index < len(arrays[array_index]):
            next_value = arrays[array_index][next_index]
            heapq.heappush(heap, (next_value, array_index, next_index))
    return result


if __name__ == "__main__":
    tests = [[[1, 4, 7, 10], [2, 5, 8], [3, 6, 9, 12, 15]],
             [[], [], []], [[1], [2], [3]], [[1, 2, 2], [2, 3, 3], [1, 3]]]
    for arrays in tests:
        merged = merge_arrays(arrays)
        expected = sorted(value for array in arrays for value in array)
        print("Arrays:", arrays)
        print("Merged:", merged)
        print("Fully Sorted:", merged == expected)
