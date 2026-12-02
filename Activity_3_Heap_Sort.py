def heap_sort(values):
    arr = values.copy()
    n = len(arr)

    def heapify(size, root):
        largest = root
        left, right = 2 * root + 1, 2 * root + 2
        if left < size and arr[left] > arr[largest]:
            largest = left
        if right < size and arr[right] > arr[largest]:
            largest = right
        if largest != root:
            arr[root], arr[largest] = arr[largest], arr[root]
            heapify(size, largest)

    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(i, 0)
    return arr


if __name__ == "__main__":
    tests = [[4, 10, 3, 5, 1], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1],
             [4, 2, 4, 1, 2], [], [10], [7, 7, 7, 7]]
    for values in tests:
        print("Original:", values)
        print("Sorted:", heap_sort(values))
