"""
Tugas DSA - Perbandingan Sorting
Nama: Budi Santoso
NIM: 11223344
"""

import time
import random


def bubble_sort(arr):
    """Bubble sort sederhana."""
    n = len(arr)
    for i in range(n):
        for j in range(n - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def selection_sort(arr):
    """Selection sort implementation."""
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def test_sorting():
    """Test sorting algorithms."""
    # Generate data
    data = []
    for i in range(100):
        data.append(random.randint(1, 100))

    print("Testing Bubble Sort...")
    arr1 = data.copy()
    start = time.time()
    bubble_sort(arr1)
    time1 = time.time() - start
    print(f"Bubble Sort: {time1} seconds")

    print("\nTesting Selection Sort...")
    arr2 = data.copy()
    start = time.time()
    selection_sort(arr2)
    time2 = time.time() - start
    print(f"Selection Sort: {time2} seconds")

    # Compare results
    print("\n--- Results ---")
    if time1 < time2:
        print("Bubble Sort is faster")
    else:
        print("Selection Sort is faster")


def main():
    """Main program."""
    print("Sorting Comparison Program")
    print("By: Budi Santoso\n")

    test_sorting()

    # Test with larger data
    print("\n\nTesting with 500 elements...")
    big_data = [random.randint(1, 1000) for _ in range(500)]

    t1 = time.time()
    bubble_sort(big_data.copy())
    bubble_time = time.time() - t1

    t2 = time.time()
    selection_sort(big_data.copy())
    selection_time = time.time() - t2

    print(f"Bubble: {bubble_time:.4f}s")
    print(f"Selection: {selection_time:.4f}s")


if __name__ == "__main__":
    main()
