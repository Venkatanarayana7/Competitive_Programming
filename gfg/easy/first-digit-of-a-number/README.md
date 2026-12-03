# First Digit of Number

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a number  **n,** find the first digit of the number.

 **Examples:** 

```
Input: n = 123
Output: 1

```

```
Input: n = 976
Output: 9
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-03T05:13:36.633Z  

```py
class Solution:
    def firstDigit(self, n: int) -> int:
       # code here
       digit = str(n)
       return digit[:1]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/first-digit-of-a-number/1)