# Sqrt(x)

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a non-negative integer `x`, return  *the square root of* `x` *rounded down to the nearest integer*. The returned integer should be  **non-negative**  as well.

You  **must not use**  any built-in exponent function or operator.

- For example, do not use pow(x, 0.5) in c++ or x ** 0.5 in python.

 

Original
Python3
 **Example 1:** 

```
Input:x = 4Output: 2
Explanation: The square root of 4 is 2, so we return 2.

```

 **Example 2:** 

```
Input:x = 8Output: 2
Explanation: The square root of 8 is 2.82842..., and since we round it down to the nearest integer, 2 is returned.

```

 

 **Constraints:** 

- 0 <= x <= 231 - 1

## Solution

**Language:** Python  
**Runtime:** 3 ms (beats 77.87%)  
**Memory:** 19.2 MB (beats 58.30%)  
**Submitted:** 2026-12-07T08:25:01.602Z  

```py
class Solution:
    def mySqrt(self, x: int) -> int:
        low, ans, high = 0, 0, x
        while (low <= high):
            mid = low + (high - low) //2
            if (mid*mid <= x):
                ans = mid
                low  = mid + 1
            else:
                high = mid -1
        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/sqrtx/)