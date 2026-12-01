# Break and Continue

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer  **n**, generate and return a list of numbers from 1 to n according to the following rules:

- Skip any number divisible by 3.
- Stop the iteration when a number divisible by 7 is encountered.
- Include all other numbers in the result.

 **Examples:** 

```
Input: n = 15
Output: [1, 2, 4, 5]
Explanation:
3 is skipped because it is divisible by 3 (continue).
6 is skipped for the same reason.
When 7 is encountered, the loop terminates (break).
```

```
Input: n = 20
Output: [1, 2, 4, 5]
Explanation:
3 is skipped because it is divisible by 3 (continue).
6 is skipped for the same reason.
When 7 is encountered, the loop terminates (break).
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-01T08:38:39.807Z  

```py
class Solution:
    def printNumbers(self, n: int) -> list[int]:
        nums = []
        for i in range(1, n+1):
            if i%7==0:
                break
            if i%3!=0:
                nums.append(i)
        return nums
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/print-numbers-with-specific-conditions/1)