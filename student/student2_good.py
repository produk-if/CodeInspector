"""
DSA Project - Sorting Performance Analysis
Student: Siti Nurhaliza
NIM: 87654321
"""

import time
import random


def bubble_sort_algorithm(numbers):
    """Bubble sort with performance tracking."""
    numbers = numbers[:]
    start_time = time.time()

    for i in range(len(numbers)):
        for j in range(len(numbers) - 1 - i):
            if numbers[j] > numbers[j + 1]:
                # Swap elements
                temp = numbers[j]
                numbers[j] = numbers[j + 1]
                numbers[j + 1] = temp

    end_time = time.time()
    return numbers, end_time - start_time


def quick_sort_algorithm(numbers):
    """Quick sort implementation."""
    start_time = time.time()

    def quick_sort_helper(arr, start, end):
        if start >= end:
            return

        # Choose pivot and partition
        pivot = arr[end]
        left = start

        for right in range(start, end):
            if arr[right] < pivot:
                arr[left], arr[right] = arr[right], arr[left]
                left += 1

        arr[left], arr[end] = arr[end], arr[left]

        # Recursively sort
        quick_sort_helper(arr, start, left - 1)
        quick_sort_helper(arr, left + 1, end)

    numbers_copy = numbers[:]
    quick_sort_helper(numbers_copy, 0, len(numbers_copy) - 1)

    end_time = time.time()
    return numbers_copy, end_time - start_time


def merge_sort_algorithm(numbers):
    """Merge sort with timing."""
    start_time = time.time()

    def merge_two_arrays(arr1, arr2):
        """Merge two sorted arrays."""
        merged = []
        i = j = 0

        while i < len(arr1) and j < len(arr2):
            if arr1[i] < arr2[j]:
                merged.append(arr1[i])
                i += 1
            else:
                merged.append(arr2[j])
                j += 1

        # Add remaining elements
        merged.extend(arr1[i:])
        merged.extend(arr2[j:])
        return merged

    def merge_sort_helper(arr):
        """Recursive merge sort."""
        if len(arr) <= 1:
            return arr

        middle = len(arr) // 2
        left_half = merge_sort_helper(arr[:middle])
        right_half = merge_sort_helper(arr[middle:])

        return merge_two_arrays(left_half, right_half)

    sorted_numbers = merge_sort_helper(numbers)
    end_time = time.time()

    return sorted_numbers, end_time - start_time


def compare_sorting_algorithms(data):
    """Compare performance of different sorting algorithms."""
    print("\n" + "="*50)
    print("SORTING PERFORMANCE COMPARISON")
    print("="*50)
    print(f"Dataset size: {len(data)}")

    # Test each algorithm
    algorithms = {
        'Bubble Sort': bubble_sort_algorithm,
        'Quick Sort': quick_sort_algorithm,
        'Merge Sort': merge_sort_algorithm
    }

    results = {}

    for name, function in algorithms.items():
        print(f"\nTesting {name}...")
        sorted_data, exec_time = function(data)
        results[name] = exec_time
        print(f"Execution time: {exec_time:.6f} seconds")

    # Show results
    print("\n" + "="*50)
    print("PERFORMANCE RANKING")
    print("="*50)

    sorted_results = sorted(results.items(), key=lambda x: x[1])

    for rank, (algo, time_taken) in enumerate(sorted_results, 1):
        print(f"{rank}. {algo}: {time_taken:.6f}s")

    print(f"\nFastest: {sorted_results[0][0]}")
    print("="*50 + "\n")

    return results


def generate_random_data(size):
    """Generate random test data."""
    return [random.randint(1, 1000) for _ in range(size)]


def run_tests():
    """Run sorting comparison tests."""
    print("\n*** SORTING ALGORITHMS COMPARISON ***")
    print("Student: Siti Nurhaliza\n")

    # Test with different sizes
    sizes = [100, 500, 1000]

    for size in sizes:
        print(f"\n{'*'*50}")
        print(f"TEST: {size} elements")
        print(f"{'*'*50}")

        test_data = generate_random_data(size)
        compare_sorting_algorithms(test_data)


if __name__ == "__main__":
    run_tests()
