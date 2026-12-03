# Decrement Array Values by 1

![Difficulty](https://img.shields.io/badge/Difficulty-Basic-red)

## Problem

Given an array  **arr[]** that contains integers. You need to decrement each element of the array by 1 and return the array.

 **Examples:** 

```
Input: arr[] = [54, 43, 2, 1, 5]
Output: 53 42 1 0 4
Explanation: Just decrement the numbers by 1.
```

```
Input: arr[] = [324, 5, 2, 2]
Output: 323 4 1 1
Explanation: Just decrement the numbers by 1.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-03T05:24:51.673Z  

```py
class Solution:
    def decrementArray(self, arr: list[int], n: int) -> list[int]:
        # code here
        for i, num in enumerate(arr):
            arr[i] = num-1
        return arr
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/decrement-array-values/1)