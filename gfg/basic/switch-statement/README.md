# Switch Statement

![Difficulty](https://img.shields.io/badge/Difficulty-Basic-red)

## Problem

Given a number  **n**, use a switch statement to print

- "Stop" if the given number is 1 (or Red light)
- "Standby" if the number is 2 (Yellow light)
- "Go" if the number is 3 (Green light).
- For any other number, print "Unknown" (without quotes).

 **Examples:** 

```
Input: n = 1
Output: Stop
```

```
Input: n = 2
Output: Standby
```

```
Input: n = 3
Output: Go
```

```
Input: n = 4
Output: Unknown
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-01T08:08:29.758Z  

```py
n = int(input())

# code here
match n:
    case 1: 
        print("Stop")
    case 2:
        print("Standby")
    case 3:
        print("Go")
    case _:
        print("Unknown")
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/switch-statement/1)