# Check Consonants and Vowels

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given a string  **s,**  containing only lowercase letters. Count the number of vowels and the number of consonants.

- If vowel count > consonant return 1.
- If vowel count < consonant return -1.
- If vowel count = consonant return 0.

 **Examples:** 

```
Input: s = thequickbrownfoxjumpsoverthelazydog
Output: -1
Explanation: The string contains 11 vowels and 24 consonants. Since the number of consonants is greater than the number of vowels, the output is -1
```

```
Input: s = aaaaaa
Output: 1
Explanation: The string contains 6 vowels and 0 consonants. Since the number of consonants is lesser than the number of vowels, the output is 1
```

```
Input: s = abab
Output: 0
Explanation: The string contains 2 vowels and 2 consonants. Since the number of consonants is same as than the number of vowels, the output is 0
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-05T06:17:19.311Z  

```py
class Solution:
    def checkString(self, s: str) -> int:
        v, c = 0, 0
        for char in s:
            if char.lower() in ['a', 'e', 'i', 'o', 'u']:
                v += 1
            elif char.isalpha():
                c += 1
        if v > c:
            return 1
        elif v < c:
            return -1
        else:
            return 0
            
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/consonants-and-vowels-check-java/1)