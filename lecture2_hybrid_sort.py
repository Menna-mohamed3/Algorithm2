import random
import time

def insertion_sort(arr, left, right):
    """Sort subarray arr[left:right+1] using Insertion Sort."""
    for i in range(left + 1, right + 1):
        key = arr[i]
        j = i - 1
        while j >= left and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

def merge(arr, left, mid, right):
    """Merge two sorted halves of arr."""
    left_part = arr[left:mid + 1]
    right_part = arr[mid + 1:right + 1]
    i = j = 0
    k = left

    while i < len(left_part) and j < len(right_part):
        if left_part[i] <= right_part[j]:
            arr[k] = left_part[i]
            i += 1
        else:
            arr[k] = right_part[j]
            j += 1
        k += 1

    while i < len(left_part):
        arr[k] = left_part[i]
        i += 1
        k += 1
    while j < len(right_part):
        arr[k] = right_part[j]
        j += 1
        k += 1

def hybrid_sort(arr, left, right, cutoff):
    """Use Insertion Sort for small subarrays, Merge Sort otherwise."""
    if right - left + 1 <= cutoff:
        insertion_sort(arr, left, right)
        return
    if left < right:
        mid = (left + right) // 2
        hybrid_sort(arr, left, mid, cutoff)
        hybrid_sort(arr, mid + 1, right, cutoff)
        merge(arr, left, mid, right)

def find_best_cutoff(size=20000, cutoffs=(1, 8, 16, 32, 64, 128)):
    random.seed(42)
    base_data = [random.randint(0, 100000) for _ in range(size)]

    best_k, best_time = None, float("inf")
    print(f"Benchmarking Hybrid Sort on n = {size}:")
    for k in cutoffs:
        data = base_data.copy()
        start = time.perf_counter()
        hybrid_sort(data, 0, len(data) - 1, cutoff=k)
        elapsed = time.perf_counter() - start
        print(f"  cutoff = {k:3d} -> {elapsed:.4f}s")
        if elapsed < best_time:
            best_time = elapsed
            best_k = k

    print(f"\nBest cutoff k = {best_k} ({best_time:.4f}s)")

if __name__ == "__main__":
    find_best_cutoff()
