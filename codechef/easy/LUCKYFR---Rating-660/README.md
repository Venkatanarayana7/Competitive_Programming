# LUCKYFR - Rating 660

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### Lucky Four

Karan likes the number  **4**  very much.

Impressed by the power of this number, Karan has begun to look for occurrences of four anywhere. He has a list of  **T**  integers, for each of them he wants to calculate the number of occurrences of the digit  **4**  in the decimal representation. He is too busy now, so please help him.

### Input Format

The first line of input consists of a single integer  **T**, denoting the number of integers in Karan's list.

Then, there are  **T**  lines, each of them contain a single integer from the list.

### Output Format

Output  **T**  lines. Each of these lines should contain the number of occurrences of the digit  **4**  in the respective integer from Karan's list.

### Constraints
- 1 ≤ T ≤ 10^5
- (Subtask 1): 0 ≤ Numbers from the list ≤ 9 - 33 points.
- (Subtask 2): 0 ≤ Numbers from the list ≤ 109 - 67 points.
### Sample 1:
Input
Output

```
5
447474
228
6664
40
81

```

```
4
0
1
1
0

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T08:59:46.723Z  

```py
import sys

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    
    t = int(data[0])
    for i in range(1, t+1):
        c = data[i].count('4')
        sys.stdout.write(str(c) + '\n')
    
    
    
if __name__ == '__main__':
    solve()

```

---

[View on CodeChef](https://www.codechef.com/problems/LUCKYFR)