class MinHeap:
    def __init__(self):
        self.heap = []

    def insert(self, value):
        self.heap.append(value)
        self._up(len(self.heap) - 1)

    def _up(self, i):
        while i > 0:
            p = (i - 1) // 2
            if self.heap[i] < self.heap[p]:
                self.heap[i], self.heap[p] = self.heap[p], self.heap[i]
                i = p
            else:
                break

    def peek(self):
        return self.heap[0] if self.heap else None

    def extract(self):
        if not self.heap:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()
        result = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._down(0)
        return result

    def _down(self, i):
        n = len(self.heap)
        while True:
            smallest = i
            left, right = 2 * i + 1, 2 * i + 2
            if left < n and self.heap[left] < self.heap[smallest]:
                smallest = left
            if right < n and self.heap[right] < self.heap[smallest]:
                smallest = right
            if smallest == i:
                break
            self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
            i = smallest

    def size(self):
        return len(self.heap)


def extract_all(values):
    h = MinHeap()
    for value in values:
        h.insert(value)
    result = []
    while h.size():
        result.append(h.extract())
    return result


if __name__ == "__main__":
    values = [5, 9, 11, 14, 19, 17, 18, 13]
    h = MinHeap()
    for value in values:
        h.insert(value)
    print("Heap:", h.heap)
    print("Peek:", h.peek())
    print("Size:", h.size())
    print("Extracted:", extract_all(values))
    for case in [[], [10], [5, 5, 5, 5], [23, 7, 15, 2, 19, 11, 30, 4, 8]]:
        print("Test:", case, "->", extract_all(case))
