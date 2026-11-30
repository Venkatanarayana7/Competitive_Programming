# Evaluate Formulae

![Difficulty](https://img.shields.io/badge/Difficulty-Basic-red)

## Problem

Given four inputs that are stored in variables  **a, b, c,**  and  **d.** You need to write an expression to evaluate the following formula. Use integer division. The expression should be a single statement.

**Examples:
**

```
Input: a = 10, b = 4, c = 7, d = 9
Output: 11
Explanation: 10 + 4 = 14, 14 // 7 = 2(Python) or 14 / 7 = 2(Java or CPP or C), 2 + 9 = 11.
```

```
Input: a = 5, b = 6, c = 8, d = 9
Output: 10
Explanation: 5 + 6 = 11, 11 // 8 = 1(Python) or 11 / 7 = 1(Java or CPP or C), 1 + 9 = 10.

```

**Constraints:
**1 ≤ a, b, c, d ≤ 100

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-30T09:53:16.724Z  

```py
a = int(input())
b = int(input())
c = int(input())
d = int(input())

# code here
e = ((a+b)//c)+d
print(e)
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/evaluate-formulae--133849/1)