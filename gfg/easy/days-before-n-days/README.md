# Day Before n Days

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two integers  **d**  and  **n.** Where  **d**  is the day, out of 7 days of the week,  **d**  varies from 0 to 6 as shown below.
0 - Sunday
1 - Monday
2 - Tuesday
3 - Wednesday
4 - Thursday
5 - Friday
6 - Saturday

You need to return the index for the day which is  **n**  days before the given day  **d.** 

 **Examples:** 

```
Input: d = 4, n = 3
Output: 1
Explanation: 3 days before the 4th is 1.
```

```
Input: d = 2, n = 19
Output: 4
Explanation: 19 days before the 2nd is 4.

```

 **Constraints:** 
0 ≤ d ≤ 6
0 ≤ n ≤ 109

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-03T05:11:08.185Z  

```py
class Solution:
    def nthDay(self, d: int, n: int) -> int:
        """ code here """
        days = [0, 1, 2, 3, 4, 5, 6]
        index = (d-n)%7
        return days[index]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/days-before-n-days/1)