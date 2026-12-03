# Search Insert Position

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a sorted array of distinct integers and a target value, return the index if the target is found. If not, return the index where it would be if it were inserted in order.

You must write an algorithm with `O(log n)` runtime complexity.

 

Original
Python3
 **Example 1:** 

```
Input:nums = [1, 3, 5, 6]target = 5Output: 2

```

 **Example 2:** 

```
Input:nums = [1, 3, 5, 6]target = 2Output: 1

```

 **Example 3:** 

```
Input:nums = [1, 3, 5, 6]target = 7Output: 4

```

 

 **Constraints:** 

- 1 <= nums.length <= 104
- -104 <= nums[i] <= 104
- nums contains distinct values sorted in ascending order.
- -104 <= target <= 104

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19.9 MB (beats 51.46%)  
**Submitted:** 2026-12-03T04:59:11.426Z  

```py
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        for i, num in enumerate(nums):
            if num >= target:
                return i

            
        return len(nums)

```

---

[View on LeetCode](https://leetcode.com/problems/search-insert-position/)