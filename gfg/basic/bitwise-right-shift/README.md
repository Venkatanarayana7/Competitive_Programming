# Bitwise Shift Operators

![Difficulty](https://img.shields.io/badge/Difficulty-Basic-red)

## Problem

Given two positive integers  **a**  and  **b**, perform a right bitwise shift of a by b positions, followed by a left bitwise shift of a by b positions. Print both results separated by a space, followed by new line.

 **Examples:** 

```
Input: a = 5, b = 2
Output: 1 20
Explanation: 5 in binary is 101. Shifting right by 2 gives 001, which equals 1. Shifting left by 2 gives 10100, which equals 20. 
```

```
Input: a = 4, b = 1
Output: 2 8
Explanation: 4 in binary is 100. Shifting right by 1 gives 010, which equals 2. Shifting left by 1 gives 1000, which equals 8. 
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-30T09:42:35.666Z  

```py
a = int(input())
b = int(input())

# code here
c, d = a>>b, a<<b
print(c,d)
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/bitwise-right-shift/1)