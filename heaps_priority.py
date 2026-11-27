import random


class BinaryHeap:
    """Array-based heap. Set is_min_heap=False for a max-heap."""

    def __init__(self, is_min_heap=True):
        self.data = []
        self.is_min_heap = is_min_heap

    def _higher_priority(self, first, second):
        if self.is_min_heap:
            return first < second
        return first > second

    def size(self):
        return len(self.data)

    def peek(self):
        if not self.data:
            raise IndexError("peek from an empty heap")
        return self.data[0]

    def insert(self, value):
        self.data.append(value)
        self._sift_up(len(self.data) - 1)

    def extract(self):
        if not self.data:
            raise IndexError("extract from an empty heap")

        top = self.data[0]
        last = self.data.pop()

        if self.data:
            self.data[0] = last
            self._sift_down(0)

        return top

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if not self._higher_priority(self.data[index], self.data[parent]):
                break
            self.data[index], self.data[parent] = (
                self.data[parent],
                self.data[index],
            )
            index = parent

    def _sift_down(self, index):
        length = len(self.data)

        while True:
            best = index
            left = 2 * index + 1
            right = 2 * index + 2

            if (left < length
                    and self._higher_priority(self.data[left], self.data[best])):
                best = left

            if (right < length
                    and self._higher_priority(self.data[right], self.data[best])):
                best = right

            if best == index:
                break

            self.data[index], self.data[best] = self.data[best], self.data[index]
            index = best


def heap_sort(values):
    """Return values sorted in ascending order using a max-heap."""
    heap = BinaryHeap(is_min_heap=False)
    for value in values:
        heap.insert(value)

    result = [heap.extract() for _ in range(heap.size())]
    result.reverse()
    return result


def kth_largest(numbers, k):
    """Find the kth largest value using a min-heap that holds at most k values."""
    if k < 1 or k > len(numbers):
        raise ValueError("k must be between 1 and the number of values")

    heap = BinaryHeap(is_min_heap=True)

    for number in numbers:
        heap.insert(number)
        if heap.size() > k:
            heap.extract()

    return heap.peek()


def merge_sorted_arrays(arrays):
    """Merge sorted arrays using a min-heap of (value, source index, item index)."""
    heap = BinaryHeap(is_min_heap=True)

    for source_index, array in enumerate(arrays):
        if array:
            heap.insert((array[0], source_index, 0))

    merged = []

    while heap.size() > 0:
        value, source_index, item_index = heap.extract()
        merged.append(value)

        next_index = item_index + 1
        if next_index < len(arrays[source_index]):
            next_value = arrays[source_index][next_index]
            heap.insert((next_value, source_index, next_index))

    return merged


def release_jobs(jobs):
    """
    Release jobs from highest to lowest priority.
    Each job is a (priority, name) pair.
    """
    heap = BinaryHeap(is_min_heap=False)
    for priority, name in jobs:
        heap.insert((priority, name))

    return [heap.extract() for _ in range(heap.size())]


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def drain_heap(heap):
    result = []
    while heap.size() > 0:
        result.append(heap.extract())
    return result


def test_heaps():
    cases = [
        [],
        [7],
        [4, 4, 2, 2, 9, 9],
        [5, 9, 11, 14, 19, 17, 18, 13],
        [random.Random(42).randint(-100, 100) for _ in range(100)],
    ]

    for values in cases:
        ascending = sorted(values)
        descending = sorted(values, reverse=True)

        min_heap = BinaryHeap(is_min_heap=True)
        max_heap = BinaryHeap(is_min_heap=False)

        for value in values:
            min_heap.insert(value)
            max_heap.insert(value)

        check(min_heap.size() == len(values), "Min-heap size mismatch")
        check(max_heap.size() == len(values), "Max-heap size mismatch")

        if values:
            check(min_heap.peek() == min(values), "Min-heap peek mismatch")
            check(max_heap.peek() == max(values), "Max-heap peek mismatch")

        check(drain_heap(min_heap) == ascending, "Min-heap extraction mismatch")
        check(drain_heap(max_heap) == descending, "Max-heap extraction mismatch")


def test_heap_sort():
    cases = [
        [4, 10, 3, 5, 1],
        [],
        [8],
        [1, 2, 3, 4, 5],        # Already sorted
        [5, 4, 3, 2, 1],        # Reverse sorted
        [4, 2, 4, 1, 2, 1],     # Duplicates
        [random.Random(24).randint(-50, 50) for _ in range(100)],
    ]

    for values in cases:
        check(heap_sort(values) == sorted(values), f"Heap sort failed: {values}")


def test_kth_largest():
    cases = [
        ([8], 1),
        ([4, 4, 2, 2, 9, 9], 3),
        ([5, 9, 11, 14, 19, 17, 18, 13], 4),
        ([random.Random(13).randint(-100, 100) for _ in range(100)], 12),
    ]

    for numbers, k in cases:
        expected = sorted(numbers, reverse=True)[k - 1]
        check(kth_largest(numbers, k) == expected, "kth_largest mismatch")

    for numbers, k in [([], 1), ([1, 2], 0), ([1, 2], 3)]:
        try:
            kth_largest(numbers, k)
        except ValueError:
            pass
        else:
            raise AssertionError("kth_largest should reject invalid k")


def test_merge():
    arrays = [
        [],
        [1],
        [1, 3, 7, 10],
        [2, 2, 8],
        [-4, 0, 5, 11, 12],
    ]
    merged = merge_sorted_arrays(arrays)
    expected = sorted(value for array in arrays for value in array)
    check(merged == expected, "Merge output mismatch")
    check(merged == sorted(merged), "Merge output is not sorted")


def test_scheduler():
    jobs = [
        (2, "write report"),
        (5, "fix urgent issue"),
        (1, "check messages"),
        (5, "review changes"),
    ]
    released = release_jobs(jobs)
    check([priority for priority, _ in released] == [5, 5, 2, 1],
          "Scheduler priority order mismatch")


if __name__ == "__main__":
    test_heaps()
    test_heap_sort()
    test_kth_largest()
    test_merge()
    test_scheduler()

    print("Min-heap extraction:",
          drain_heap_from_values([5, 9, 11, 14, 19, 17, 18, 13], True))
    print("Max-heap extraction:",
          drain_heap_from_values([5, 9, 11, 14, 19, 17, 18, 13], False))
    print("Heap sort:", heap_sort([4, 10, 3, 5, 1]))
    print("4th largest:", kth_largest([5, 9, 11, 14, 19, 17, 18, 13], 4))
    print("Merged arrays:",
          merge_sorted_arrays([[1, 4, 7], [2, 5], [3, 6, 8, 9]]))
    print("Scheduler release order:",
          release_jobs([(2, "write report"),
                        (5, "fix urgent issue"),
                        (1, "check messages"),
                        (5, "review changes")]))
    print("All checks passed.")
