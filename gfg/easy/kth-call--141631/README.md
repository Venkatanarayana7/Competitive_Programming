# Kth call

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a function  **utility()** which prints  **count** every time it is called. The function will be called by the driver's code  **n** times.

You just need to declare count variable in its right place in the code.

 **Examples:** 

```
Input: n = 4
Output: 1 2 3 4
```

```
Input: n = 2
Output: 1 2
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-03T05:07:45.074Z  

```py
class Solution:

    # declare the variable count here
    cnt = 0

    def utility(self):

        # make count variable global

        # Increase the count by 1
        self.cnt += 1

        # Print the count
        print(self.cnt, end=' ')

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/kth-call--141631/1)