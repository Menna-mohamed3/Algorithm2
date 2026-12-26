import csv
import random
import time
import matplotlib.pyplot as plt

def insertion_sort(arr):
    """Sort arr in-place and return (comparisons, shifts)."""
    comparisons = 0
    shifts = 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                shifts += 1
                j -= 1
            else:
                break
        arr[j + 1] = key
    return comparisons, shifts

def merge_sort(arr):
    """Standard Merge Sort returning a new sorted list."""
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def run_experiment():
    sizes = [100, 500, 1000, 2000, 3000, 4000, 5000]
    cases = ["sorted", "reversed", "random"]
    results = []

    random.seed(42)
    for n in sizes:
        base_random = [random.randint(0, 100000) for _ in range(n)]
        datasets = {
            "sorted": list(range(n)),
            "reversed": list(range(n, 0, -1)),
            "random": base_random,
        }

        for case in cases:
            # Insertion Sort
            arr_ins = datasets[case].copy()
            start = time.perf_counter()
            comps, shifts = insertion_sort(arr_ins)
            ins_time = time.perf_counter() - start

            # Merge Sort
            arr_mrg = datasets[case].copy()
            start = time.perf_counter()
            merge_sort(arr_mrg)
            mrg_time = time.perf_counter() - start

            results.append([n, case, comps, shifts, round(ins_time, 6), round(mrg_time, 6)])
            print(f"n={n:4d} | {case:8s} | ins={ins_time:.5f}s (c={comps}, s={shifts}) | merge={mrg_time:.5f}s")

    # Save results to CSV
    with open("lecture1_results.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["size", "case", "comparisons", "shifts", "insertion_time_s", "merge_time_s"])
        writer.writerows(results)

    # Plot running time analysis
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5), sharey=False)
    for ax, case in zip(axes, cases):
        ins_times = [r[4] for r in results if r[1] == case]
        mrg_times = [r[5] for r in results if r[1] == case]
        ax.plot(sizes, ins_times, marker="o", label="Insertion Sort")
        ax.plot(sizes, mrg_times, marker="s", label="Merge Sort")
        ax.set_title(f"{case.capitalize()} Input")
        ax.set_xlabel("Input Size (n)")
        ax.set_ylabel("Time (seconds)")
        ax.legend()
        ax.grid(True, linestyle="--", alpha=0.5)

    plt.suptitle("Empirical Analysis: Insertion Sort vs Merge Sort")
    plt.tight_layout()
    plt.savefig("lecture1_running_time_analysis.png", dpi=150)
    print("\nSaved 'lecture1_results.csv' and 'lecture1_running_time_analysis.png'.")

if __name__ == "__main__":
    run_experiment()
