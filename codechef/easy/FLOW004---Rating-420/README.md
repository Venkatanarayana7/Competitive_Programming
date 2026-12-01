# FLOW004 - Rating 420

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### First and Last Digit

Given an integer  **N** . Write a program to obtain the sum of the first and last digits of this number.

### Input Format

The first line contains an integer  **T**, the total number of test cases. Then follow  **T**  lines, each line contains an integer  **N**.

### Output Format

For each test case, display the sum of first and last digits of  **N**  in a new line.

### Constraints
- $1 \leq T \leq 1000$
- $1 \leq N \leq 1000000$
### Sample 1:
Input
Output

```
3 
1234
124894
242323

```

```
5
5
5
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-01T10:03:29.883Z  

```py
import sys
def solve():
    data = sys.stdin.read().split()
    if not data:
        return 
    
    t = int(data[0])
    for i in range(1, t+1):
        num_str = data[i]
        ans = int(num_str[0]) + int(num_str[-1])
        print(ans)
        
if __name__ == "__main__":
    solve()
```

---

[View on CodeChef](https://www.codechef.com/problems/FLOW004)