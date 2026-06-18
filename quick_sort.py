def quicksort(arr,st,end):
    if st<end:
        pivot_id=partition(arr,st,end)
        quicksort(arr,st,pivot_id-1)
        quicksort(arr,pivot_id+1,end)

def partition(arr,st,end):
    pivot=arr[end]
    idx=st-1
    for j in range(st,end):
        if arr[j]<=pivot:
            idx+=1
            arr[j],arr[idx]=arr[idx],arr[j]
    idx+=1
    arr[idx],arr[end]=arr[end],arr[idx]
    return idx


if __name__=="__main__":
    list1=[3,5,9,12,0,15,3]
    quicksort(list1,0,len(list1)-1)
    print(list1)

"""
    Controls the recursive divide-and-conquer strategy of the algorithm.
    
    ========================================================================
    TIME COMPLEXITY (Overall):
    ========================================================================
    1. Best Case: O(n log n)
       - Scenario: The partition function always picks a pivot that splits the 
         subarray into two perfectly equal halves.
       - Math: The recursion tree has a height of log2(n). At each of these 
         levels, the total work done across all partitions combined is O(n). 
         Multiplying the work per level by the total levels yields O(n log n).
         
    2. Average Case: O(n log n)
       - Scenario: In real-world data, the pivot splits the array into random 
         proportions (e.g., a 10/90 split or a 25/75 split).
       - Math: Even with a consistently lopsided split like 10/90, the depth of 
         the recursion tree remains logarithmic, meaning it scales as O(log n). 
         Thus, average runtime remains highly efficient at O(n log n).
         
    3. Worst Case: O(n^2)
       - Scenario: The input array is already perfectly sorted (ascending or 
         descending), or all elements are identical.
       - Math: Because this code strictly picks the LAST element (arr[end]) as 
         the pivot, a sorted array means the pivot is always the absolute largest 
         or smallest element. 
         Consequently, one partition receives 0 elements while the other receives 
         (n - 1) elements. The recursion tree degenerates into a linear chain of 
         depth 'n'. Total comparisons become: n + (n-1) + (n-2) + ... + 1 = O(n^2).

    ========================================================================
    SPACE COMPLEXITY (Overall):
    ========================================================================
    QuickSort is an "in-place" algorithm, meaning it doesn't duplicate the 
    input array. Auxiliary memory is dictated entirely by the call stack.
    
    1. Best/Average Case: O(log n)
       - When the array partitions evenly, the maximum number of unresolved 
         stack frames residing in memory simultaneously is proportional to the 
         height of the balanced recursion tree: O(log n).
         
    2. Worst Case: O(n)
       - When partitioning is highly unbalanced (e.g., sorted arrays), the 
         recursion tree behaves like a linked list. The call stack builds up 
         to a maximum depth of 'n' frames, resulting in an O(n) space footprint. 
         On very large arrays, this can cause a RecursionError/Stack Overflow.
"""