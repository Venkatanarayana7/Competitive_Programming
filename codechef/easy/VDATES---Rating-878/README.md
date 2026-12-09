# VDATES - Rating 878

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

_Description not available._

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-09T12:53:28.714Z  

```py
import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return 
    
    t = int(input_data[0])
    index = 1
    for _ in range(t):
        a = int(input_data[index])
        b = int(input_data[index + 1])
        c = int(input_data[index + 2])
        index += 3
        
        years = (b-a) // c
        print(years)

        
if __name__ == '__main__':
    solve()
```

---

[View on CodeChef](https://www.codechef.com/problems/VDATES)