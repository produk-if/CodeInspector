"""
Sorting Algorithms Comparison Project
Student: Ahmad Rizki
NIM: 12345678

This project compares different sorting algorithms performance
"""

import time
import random
from typing import List, Tuple


class AlgorithmComparator:
    """Compare sorting algorithms performance."""

    def __init__(self):
        self.results = {}

    def bubble_sort(self, arr: List[int]) -> Tuple[List[int], float]:
        """
        Bubble Sort implementation
        O(n^2) time complexity
        """
        arr = arr.copy()
        n = len(arr)
        start = time.time()

        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True
            if not swapped:
                break

        elapsed = time.time() - start
        return arr, elapsed

    def quick_sort(self, arr: List[int]) -> Tuple[List[int], float]:
        """
        Quick Sort implementation
        O(n log n) average case
        """
        arr = arr.copy()
        start = time.time()

        def quick_sort_recursive(arr, low, high):
            if low < high:
                pivot_idx = partition(arr, low, high)
                quick_sort_recursive(arr, low, pivot_idx - 1)
                quick_sort_recursive(arr, pivot_idx + 1, high)

        def partition(arr, low, high):
            pivot = arr[high]
            i = low - 1
            for j in range(low, high):
                if arr[j] <= pivot:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]
            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            return i + 1

        quick_sort_recursive(arr, 0, len(arr) - 1)
        elapsed = time.time() - start
        return arr, elapsed

    def merge_sort(self, arr: List[int]) -> Tuple[List[int], float]:
        """
        Merge Sort implementation
        O(n log n) time complexity
        """
        arr = arr.copy()
        start = time.time()

        def merge_sort_recursive(arr):
            if len(arr) <= 1:
                return arr

            mid = len(arr) // 2
            left = merge_sort_recursive(arr[:mid])
            right = merge_sort_recursive(arr[mid:])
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

        sorted_arr = merge_sort_recursive(arr)
        elapsed = time.time() - start
        return sorted_arr, elapsed

    def run_comparison(self, data: List[int]) -> dict:
        """Run comparison of all algorithms."""
        print(f"\n{'='*60}")
        print("SORTING COMPARISON ANALYSIS")
        print(f"{'='*60}")
        print(f"Data size: {len(data)}")
        print(f"Sample data: {data[:10]}...")

        print("\n[1/3] Testing Bubble Sort...")
        sorted_b, time_b = self.bubble_sort(data)
        print(f"      Time: {time_b:.6f}s")

        print("[2/3] Testing Quick Sort...")
        sorted_q, time_q = self.quick_sort(data)
        print(f"      Time: {time_q:.6f}s")

        print("[3/3] Testing Merge Sort...")
        sorted_m, time_m = self.merge_sort(data)
        print(f"      Time: {time_m:.6f}s")

        results = {
            'bubble_sort': {'time': time_b, 'sorted': sorted_b},
            'quick_sort': {'time': time_q, 'sorted': sorted_q},
            'merge_sort': {'time': time_m, 'sorted': sorted_m}
        }

        self.display_results(results)
        return results

    def display_results(self, results: dict):
        """Display comparison results."""
        print(f"\n{'='*60}")
        print("RESULTS")
        print(f"{'='*60}\n")

        sorted_by_time = sorted(results.items(), key=lambda x: x[1]['time'])

        for idx, (name, data) in enumerate(sorted_by_time, 1):
            print(f"{idx}. {name.upper()}: {data['time']:.6f} seconds")

        print(f"\n🏆 Winner: {sorted_by_time[0][0].upper()}")
        print(f"{'='*60}\n")


def create_test_data(size: int) -> List[int]:
    """Generate random test data."""
    return [random.randint(1, 1000) for _ in range(size)]


def main():
    """Main execution."""
    print("\nSorting Algorithms Comparison")
    print("Student: Ahmad Rizki\n")

    test_sizes = [100, 500, 1000]

    for size in test_sizes:
        print(f"\n{'#'*60}")
        print(f"Testing with {size} elements")
        print(f"{'#'*60}")

        data = create_test_data(size)
        comparator = AlgorithmComparator()
        comparator.run_comparison(data)


if __name__ == "__main__":
    main()
