# Sort Strings Ignoring Case

![Difficulty](https://img.shields.io/badge/Difficulty-Basic-red)

## Problem

Given a string array  **arr[]**, sort the array lexicographically while ignoring the case.

 **Examples:** 

```
Input: arr[] = ["Abc", "Xyz", "fghfg", "adas", "tuTY", "dsa"]
Output: Abc adas dsa fghfg tuTY Xyz
Explanation: We ignore the case and sort it lexicographically, so we get Abc adas dsa fghfg tuTY Xyz.
```

```
Input: arr[] = ["week", "GEEKS"]
Output: GEEKS week
Explanation: We ignore the case and sort it lexicographically, so we get GEEKS week.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-03T05:42:43.249Z  

```py
class Solution:
    def sortByComparator(self, arr: list[str]) -> None:
        arr.sort(key=str.lower)
        return arr
        
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/comparator-sort-strings/1)