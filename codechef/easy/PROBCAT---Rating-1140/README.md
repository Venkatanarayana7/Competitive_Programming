# PROBCAT - Rating 1140

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-09T13:16:17.969Z  

```py
import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return 
    t = int(input_data[0])
    index = 1
    for _ in range(t):
        n = int(input_data[index])
        a = int(input_data[index + 1])
        b = int(input_data[index + 2])
        c = int(input_data[index + 3])
        index += 4
        
        if b >= n and (a+c) >= n:
            print("YES")
        else:
            print("NO")
    
if __name__ == '__main__':
    solve()
```

---

[View on CodeChef](https://www.codechef.com/problems/PROBCAT)