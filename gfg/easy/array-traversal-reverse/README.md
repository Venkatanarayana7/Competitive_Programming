# Array Reverse Traversal

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array  **arr[]**  containing  **n**  integers. Print the elements of the array in reverse order on a single line, with a space separating consecutive elements.

 **Examples:** 

```
Input: n = 5, arr[] = [54, 43, 2, 1, 5]
Output: 5 1 2 43 54
Explanation: Just traverse in reverse and print the numbers.
```

```
Input: n = 4, arr[] = [324, 5, 2, 2]
Output: 2 2 5 324
Explanation: Just traverse in reverse and print the numbers.
```

 **Constraints:** 
1≤ n ≤ 10
1 ≤ elements of arr ≤ 103

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-03T05:28:22.815Z  

```py
class Solution:
    def arrayTraversalReverse(self, arr, n):
        i = len(arr) -1
        while i >= 0:
            print(arr[i], end=" ")
            i-=1
            
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/array-traversal-reverse/1)