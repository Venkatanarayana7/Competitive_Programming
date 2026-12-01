# For Loop

![Difficulty](https://img.shields.io/badge/Difficulty-Basic-red)

## Problem

Given a number  **n**, print the first n positive even numbers in increasing order in a single line using a for loop.

 **Examples:** 

```
Input: n = 2
Output: 2 4
Explanation: The first 2 positive even numbers are 2 and 4.
```

```
Input: n = 6
Output: 2 4 6 8 10 12 
Explanation: The first 6 positive even numbers are 2, 4, 6, 8, 10 and 12.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-01T08:25:49.241Z  

```py
if __name__ == "__main__":
    n = int(input())

    def even(num):
        print(num*2, end=" ")
        
        
    for i in range(1, n):
        even(i)
    print(n*2, end="")
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/java-loops-set-11726/1)