"""
Data Structures and Algorithms - Sorting Comparison Project
Visual analysis and performance comparison of sorting algorithms

Author: Reference Implementation
Date: 2024
"""

import time
import random
from typing import List, Tuple


class SortingComparison:
    """Class to compare different sorting algorithms."""

    def __init__(self):
        """Initialize the sorting comparison tool."""
        self.results = {}

    def bubble_sort(self, arr: List[int]) -> Tuple[List[int], float]:
        """
        Bubble Sort Algorithm
        Time Complexity: O(n^2)
        Space Complexity: O(1)

        Args:
            arr: List of integers to sort

        Returns:
            Tuple of (sorted array, execution time)
        """
        arr = arr.copy()
        n = len(arr)
        start_time = time.time()

        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True
            if not swapped:
                break

        execution_time = time.time() - start_time
        return arr, execution_time

    def quick_sort(self, arr: List[int]) -> Tuple[List[int], float]:
        """
        Quick Sort Algorithm
        Time Complexity: O(n log n) average, O(n^2) worst
        Space Complexity: O(log n)

        Args:
            arr: List of integers to sort

        Returns:
            Tuple of (sorted array, execution time)
        """
        arr = arr.copy()
        start_time = time.time()

        def _quick_sort_helper(arr, low, high):
            if low < high:
                pi = self._partition(arr, low, high)
                _quick_sort_helper(arr, low, pi - 1)
                _quick_sort_helper(arr, pi + 1, high)

        _quick_sort_helper(arr, 0, len(arr) - 1)
        execution_time = time.time() - start_time
        return arr, execution_time

    def _partition(self, arr: List[int], low: int, high: int) -> int:
        """Partition helper for quick sort."""
        pivot = arr[high]
        i = low - 1

        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]

        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1

    def merge_sort(self, arr: List[int]) -> Tuple[List[int], float]:
        """
        Merge Sort Algorithm
        Time Complexity: O(n log n)
        Space Complexity: O(n)

        Args:
            arr: List of integers to sort

        Returns:
            Tuple of (sorted array, execution time)
        """
        arr = arr.copy()
        start_time = time.time()

        def _merge_sort_helper(arr):
            if len(arr) <= 1:
                return arr

            mid = len(arr) // 2
            left = _merge_sort_helper(arr[:mid])
            right = _merge_sort_helper(arr[mid:])

            return self._merge(left, right)

        sorted_arr = _merge_sort_helper(arr)
        execution_time = time.time() - start_time
        return sorted_arr, execution_time

    def _merge(self, left: List[int], right: List[int]) -> List[int]:
        """Merge helper for merge sort."""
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

    def compare_all(self, arr: List[int]) -> dict:
        """
        Compare all sorting algorithms.

        Args:
            arr: List of integers to sort

        Returns:
            Dictionary with results for each algorithm
        """
        print(f"\n{'='*60}")
        print("SORTING ALGORITHMS COMPARISON")
        print(f"{'='*60}")
        print(f"Array size: {len(arr)}")
        print(f"Original array (first 10): {arr[:10]}...")

        # Bubble Sort
        print("\n[1/3] Running Bubble Sort...")
        sorted_bubble, time_bubble = self.bubble_sort(arr)
        print(f"      Completed in {time_bubble:.6f} seconds")

        # Quick Sort
        print("[2/3] Running Quick Sort...")
        sorted_quick, time_quick = self.quick_sort(arr)
        print(f"      Completed in {time_quick:.6f} seconds")

        # Merge Sort
        print("[3/3] Running Merge Sort...")
        sorted_merge, time_merge = self.merge_sort(arr)
        print(f"      Completed in {time_merge:.6f} seconds")

        results = {
            'bubble_sort': {
                'time': time_bubble,
                'sorted': sorted_bubble,
                'complexity': 'O(n^2)'
            },
            'quick_sort': {
                'time': time_quick,
                'sorted': sorted_quick,
                'complexity': 'O(n log n)'
            },
            'merge_sort': {
                'time': time_merge,
                'sorted': sorted_merge,
                'complexity': 'O(n log n)'
            }
        }

        self._print_summary(results)
        return results

    def _print_summary(self, results: dict):
        """Print comparison summary."""
        print(f"\n{'='*60}")
        print("PERFORMANCE SUMMARY")
        print(f"{'='*60}")

        sorted_results = sorted(results.items(), key=lambda x: x[1]['time'])

        print(f"\n{'Algorithm':<15} {'Time (s)':<12} {'Complexity':<15} {'Rank'}")
        print("-" * 60)

        for rank, (name, data) in enumerate(sorted_results, 1):
            algo_name = name.replace('_', ' ').title()
            print(f"{algo_name:<15} {data['time']:<12.6f} {data['complexity']:<15} #{rank}")

        fastest = sorted_results[0][0].replace('_', ' ').title()
        print(f"\n🏆 Fastest Algorithm: {fastest}")
        print(f"{'='*60}\n")

    def visualize_comparison(self, results: dict):
        """
        Create simple ASCII bar chart visualization.

        Args:
            results: Dictionary with algorithm results
        """
        print("PERFORMANCE VISUALIZATION")
        print("-" * 60)

        max_time = max(data['time'] for data in results.values())

        for name, data in results.items():
            algo_name = name.replace('_', ' ').title()
            bar_length = int((data['time'] / max_time) * 40)
            bar = "█" * bar_length
            print(f"{algo_name:<15} {bar} {data['time']:.6f}s")

        print("-" * 60 + "\n")


def generate_test_data(size: int, data_type: str = 'random') -> List[int]:
    """
    Generate test data for sorting.

    Args:
        size: Size of the array
        data_type: Type of data ('random', 'sorted', 'reversed')

    Returns:
        List of integers
    """
    if data_type == 'random':
        return [random.randint(1, 1000) for _ in range(size)]
    elif data_type == 'sorted':
        return list(range(1, size + 1))
    elif data_type == 'reversed':
        return list(range(size, 0, -1))
    else:
        return [random.randint(1, 1000) for _ in range(size)]


def main():
    """Main function to run the comparison."""
    print("\n" + "="*60)
    print("DATA STRUCTURES & ALGORITHMS")
    print("Sorting Algorithm Comparison Tool")
    print("="*60 + "\n")

    # Test with different array sizes
    sizes = [100, 500, 1000]

    for size in sizes:
        print(f"\n{'#'*60}")
        print(f"TEST: Array Size = {size}")
        print(f"{'#'*60}")

        # Generate random test data
        test_data = generate_test_data(size, 'random')

        # Create comparison object
        comparator = SortingComparison()

        # Run comparison
        results = comparator.compare_all(test_data)

        # Visualize results
        comparator.visualize_comparison(results)

    print("\n" + "="*60)
    print("COMPARISON COMPLETE")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
