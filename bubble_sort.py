def bubble_sort(arr):
    """
    Time Complexity:
      - Best Case: O(n) -> When the array is already sorted; exits after 1 pass.
      - Average/Worst Case: O(n^2) -> When the array is reversed or randomized.
    Space Complexity: O(1) -> In-place sorting; uses no extra memory.
    """
    n = len(arr)
    for i in range(n):
        # Flag to track if any swaps occur during this pass
        swapped = False
        
        # Last i elements are already in place; no need to recheck them
        for j in range(0, n - i - 1):
            # If current element is larger than the next, swap them
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True  # A swap occurred, array is not fully sorted yet
                
        # Optimization: If no elements were swapped, the array is already sorted
        if not swapped:
            break

if __name__ == "__main__":
    list1 = [2, 13, 9, 4, 12, 0, 1, 5, -1]
    bubble_sort(list1)
    print(list1)
