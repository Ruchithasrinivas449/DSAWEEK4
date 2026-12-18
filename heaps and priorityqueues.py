# Heaps & Priority Queues

import heapq
from collections import Counter


# Implement Min Heap and Max Heap
class MinHeap:
    def __init__(self):
        self.values = []

    def push(self, value):
        heapq.heappush(self.values, value)

    def pop(self):
        if not self.values:
            raise IndexError("Cannot remove an item from an empty heap")
        return heapq.heappop(self.values)

    def peek(self):
        if not self.values:
            raise IndexError("The heap is empty")
        return self.values[0]

    def is_empty(self):
        return len(self.values) == 0


class MaxHeap:
    def __init__(self):
        # Store negative values so Python's min heap behaves like a max heap.
        self.values = []

    def push(self, value):
        heapq.heappush(self.values, -value)

    def pop(self):
        if not self.values:
            raise IndexError("Cannot remove an item from an empty heap")
        return -heapq.heappop(self.values)

    def peek(self):
        if not self.values:
            raise IndexError("The heap is empty")
        return -self.values[0]

    def is_empty(self):
        return len(self.values) == 0


# Find the Kth Largest Element in an Array
def kth_largest(numbers, k):
    if k < 1 or k > len(numbers):
        raise ValueError("k must be between 1 and the number of values")

    return heapq.nlargest(k, numbers)[-1]


# Find the Kth Smallest Element
def kth_smallest(numbers, k):
    if k < 1 or k > len(numbers):
        raise ValueError("k must be between 1 and the number of values")

    return heapq.nsmallest(k, numbers)[-1]


# Merge K Sorted Arrays
def merge_k_sorted_arrays(arrays):
    merged = []
    min_heap = []

    # Add the first value from each non-empty array.
    for array_number, array in enumerate(arrays):
        if array:
            heapq.heappush(min_heap, (array[0], array_number, 0))

    while min_heap:
        value, array_number, value_index = heapq.heappop(min_heap)
        merged.append(value)

        next_index = value_index + 1
        if next_index < len(arrays[array_number]):
            next_value = arrays[array_number][next_index]
            heapq.heappush(
                min_heap,
                (next_value, array_number, next_index)
            )

    return merged


# Find the Top K Frequent Elements
def top_k_frequent(numbers, k):
    if k < 0:
        raise ValueError("k cannot be negative")

    frequencies = Counter(numbers)
    return [number for number, count in frequencies.most_common(k)]


# Example usage
if __name__ == "__main__":
    min_heap = MinHeap()
    max_heap = MaxHeap()

    for number in [8, 3, 10, 1, 6]:
        min_heap.push(number)
        max_heap.push(number)

    print("Smallest value in min heap:", min_heap.peek())
    print("Largest value in max heap:", max_heap.peek())
    print("Remove from min heap:", min_heap.pop())
    print("Remove from max heap:", max_heap.pop())

    values = [7, 10, 4, 3, 20, 15]
    print("3rd largest:", kth_largest(values, 3))
    print("2nd smallest:", kth_smallest(values, 2))

    sorted_arrays = [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
    print("Merged arrays:", merge_k_sorted_arrays(sorted_arrays))

    frequent_values = [1, 1, 1, 2, 2, 3]
    print("Top 2 frequent:", top_k_frequent(frequent_values, 2))