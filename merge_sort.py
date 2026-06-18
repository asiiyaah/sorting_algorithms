def mergesort(arr,low,high):
    if low<high:
        mid=(low+high) // 2
        mergesort(arr,low,mid)
        mergesort(arr,mid+1,high)
        merge(arr,low,mid,high)

def merge(arr,low,mid,high):
    temp=[]
    left=low
    right=mid+1

    while left<=mid and right<=high:
        if arr[left]<=arr[right]:
            temp.append(arr[left])
            left+=1
        else:
            temp.append(arr[right])
            right+=1


    while left<=mid:
        temp.append(arr[left])
        left+=1
      

    while right<=high:
        temp.append(arr[right])
        right+=1

    for i in range(low,high+1):
        arr[i]=temp[i-low]

if __name__=="__main__":
    list1=[2,13,9,4,12,0,1,5,-1]
    mergesort(list1,0,len(list1)-1)
    print(list1)

"""
    Controls the recursive divide-and-conquer strategy of the algorithm.
    
    ========================================================================
    TIME COMPLEXITY (Overall): O(n log n) - Consistent across all cases
    ========================================================================
    Unlike Quick Sort, Merge Sort guarantees the exact same time complexity 
    regardless of whether the input data is random, sorted, or reverse-sorted.
    
    1. Best, Average, and Worst Case: O(n log n)
       - Scenario: Every single input configuration yields the same performance.
       - Math: The algorithm splits the array perfectly in half at every step, 
         creating a balanced binary recursion tree of height log2(n). At each 
         of these levels, the total work done by the merge step across all 
         subarrays combined is O(n). Multiplying the work per level by the 
         total levels yields a rock-solid O(n log n) runtime.

    ========================================================================
    SPACE COMPLEXITY (Overall): O(n)
    ========================================================================
    Merge Sort is NOT an "in-place" algorithm. Its memory footprint scales 
    linearly with the size of the input data.
    
    1. Auxiliary Data Space: O(n)
       - During the merge step, the algorithm must allocate a temporary list 
         (`temp`) to hold elements before copying them back to the original array. 
         At the final merge level, this temporary storage reaches size 'n'.
         
    2. Call Stack Space: O(log n)
       - The maximum number of unresolved stack frames residing in memory 
         simultaneously corresponds to the maximum depth of the recursion 
         tree, which is log2(n).
         
    3. Total Combined Space: O(n) + O(log n) = O(n)
       - Since O(n) dominates O(log n) as the array grows larger, the final 
         space complexity simplifies entirely to O(n).
"""