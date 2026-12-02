import heapq


def kth_largest(numbers, k):
    if k < 1 or k > len(numbers):
        return None
    heap = []
    for number in numbers:
        heapq.heappush(heap, number)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


if __name__ == "__main__":
    tests = [([3, 2, 1, 5, 6, 4], 2), ([9], 1), ([5, 5, 5, 5], 2),
             ([23, 7, 15, 2, 19, 11, 30, 4, 8], 3), ([], 1), ([1, 2, 3], 4)]
    for numbers, k in tests:
        result = kth_largest(numbers, k)
        verified = sorted(numbers, reverse=True)[k - 1] if 1 <= k <= len(numbers) else None
        print("Numbers:", numbers, "| K:", k)
        print("Kth Largest:", result, "| Verified:", verified)
