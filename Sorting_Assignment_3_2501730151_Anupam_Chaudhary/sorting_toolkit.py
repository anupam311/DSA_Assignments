# sorting_toolkit.py
# Unit-3 Assignment: Sorting Performance Analyzer (SPA)
# Author: Anupam Chaudhary (Roll No.: 2501730151)
# Course: Data Structures (ETCCDS202)
# ---------------------------------------------------------

import time
import random
import copy

# ===============================================================
# Task 1: Core Sorting Algorithms
# ===============================================================

# --- Insertion Sort ---
def insertion_sort(arr):
    """
    Stable, in-place sort. O(n^2) time, O(1) space.
    Best case O(n) for nearly sorted data.
    """
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


# --- Merge Sort ---
def merge(left, right):
    """Merge two sorted lists into one sorted list (stable)."""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        # <= ensures stability (left element preferred on tie)
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(arr):
    """
    Stable, out-of-place sort. O(n log n) time, O(n) extra space.
    """
    if len(arr) <= 1:
        return arr[:]
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


# --- Quick Sort ---
def _partition(arr, low, high):
    """
    Lomuto partition scheme. Pivot = last element.
    Returns final pivot index.
    """
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def _quick_sort_helper(arr, low, high):
    if low < high:
        pi = _partition(arr, low, high)
        _quick_sort_helper(arr, low, pi - 1)
        _quick_sort_helper(arr, pi + 1, high)


def quick_sort(arr, low=None, high=None):
    """
    In-place (typically), not stable. Average O(n log n), worst O(n^2).
    Pivot strategy: last element (Lomuto).
    """
    a = arr[:]
    if low is None:
        low = 0
    if high is None:
        high = len(a) - 1
    _quick_sort_helper(a, low, high)
    return a


# ===============================================================
# Correctness Check
# ===============================================================
def correctness_check():
    test = [5, 2, 9, 1, 5, 6]
    expected = [1, 2, 5, 5, 6, 9]
    print("=== Correctness Check ===")
    print(f"  Input:    {test}")
    print(f"  Expected: {expected}")
    for name, fn in [("Insertion Sort", insertion_sort),
                     ("Merge Sort",     merge_sort),
                     ("Quick Sort",     quick_sort)]:
        result = fn(test)
        status = "PASS" if result == expected else "FAIL"
        print(f"  {name:15}: {result}  [{status}]")


# ===============================================================
# Task 2A: Timing Utility
# ===============================================================
def measure_time(sort_func, arr):
    """
    Times sort_func on a fresh copy of arr.
    Returns elapsed time in milliseconds.
    """
    arr_copy = copy.deepcopy(arr)
    start = time.perf_counter()
    sort_func(arr_copy)
    end = time.perf_counter()
    return (end - start) * 1000  # ms


# ===============================================================
# Task 2B: Dataset Generator
# ===============================================================
SEED = 42
SIZES = [1000, 5000, 10000]

def generate_datasets():
    """Returns dict: {(type, size): list}"""
    datasets = {}
    rng = random.Random(SEED)
    for n in SIZES:
        random_list  = [rng.randint(1, 100000) for _ in range(n)]
        sorted_list  = list(range(1, n + 1))
        reverse_list = list(range(n, 0, -1))
        datasets[("random",  n)] = random_list
        datasets[("sorted",  n)] = sorted_list
        datasets[("reverse", n)] = reverse_list
    return datasets


# ===============================================================
# Task 2C: Run Experiments
# ===============================================================
def run_experiments(datasets):
    algorithms = [
        ("Insertion Sort", insertion_sort),
        ("Merge Sort",     merge_sort),
        ("Quick Sort",     quick_sort),
    ]
    results = {}  # {(dtype, size, algo_name): ms}

    for (dtype, size), data in datasets.items():
        for algo_name, algo_fn in algorithms:
            ms = measure_time(algo_fn, data)
            results[(dtype, size, algo_name)] = ms

    return results


def print_results_table(results):
    dtypes = ["random", "sorted", "reverse"]
    algos  = ["Insertion Sort", "Merge Sort", "Quick Sort"]

    for dtype in dtypes:
        label = {"random": "Random", "sorted": "Already Sorted",
                 "reverse": "Reverse Sorted"}[dtype]
        print(f"\n{'='*62}")
        print(f"  Input Type: {label}")
        print(f"{'='*62}")
        header = f"  {'Size':>7}  {'Insertion Sort':>16}  {'Merge Sort':>12}  {'Quick Sort':>12}"
        print(header)
        print(f"  {'-'*7}  {'-'*16}  {'-'*12}  {'-'*12}")
        for size in SIZES:
            row = f"  {size:>7}"
            for algo in algos:
                ms = results[(dtype, size, algo)]
                row += f"  {ms:>13.2f} ms"
            print(row)


# ===============================================================
# Main Runner
# ===============================================================
if __name__ == "__main__":
    import sys

    # Increase recursion limit for Quick Sort on large sorted inputs
    sys.setrecursionlimit(20000)

    print("╔══════════════════════════════════════════════════════════╗")
    print("║   Sorting Performance Analyzer (SPA) — Unit 3            ║")
    print("║   Author: Anupam Chaudhary  |  Roll: 2501730151          ║")
    print("╚══════════════════════════════════════════════════════════╝")

    print()
    correctness_check()

    print("\n\nGenerating datasets (seed=42)...")
    datasets = generate_datasets()
    print("  Datasets ready: 3 types × 3 sizes = 9 datasets")

    print("\nRunning timing experiments (27 total)...")
    results = run_experiments(datasets)
    print("  Done.\n")

    print_results_table(results)

    print("\n\n=== Properties Summary ===")
    print(f"  {'Algorithm':16}  {'Stable':6}  {'In-Place':9}  {'Best':10}  {'Average':10}  {'Worst':10}")
    print(f"  {'-'*16}  {'-'*6}  {'-'*9}  {'-'*10}  {'-'*10}  {'-'*10}")
    props = [
        ("Insertion Sort", "Yes", "Yes", "O(n)", "O(n^2)", "O(n^2)"),
        ("Merge Sort",     "Yes", "No",  "O(n logn)", "O(n logn)", "O(n logn)"),
        ("Quick Sort",     "No",  "Yes", "O(n logn)", "O(n logn)", "O(n^2)"),
    ]
    for p in props:
        print(f"  {p[0]:16}  {p[1]:6}  {p[2]:9}  {p[3]:10}  {p[4]:10}  {p[5]:10}")
    print()
