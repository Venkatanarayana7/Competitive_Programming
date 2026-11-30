# Valid Parentheses

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string `s` containing just the characters `'('`, `')'`, `'{'`, `'}'`, `'['` and `']'`, determine if the input string is valid.

An input string is valid if:

- Open brackets must be closed by the same type of brackets.
- Open brackets must be closed in the correct order.
- Every close bracket has a corresponding open bracket of the same type.

 

Original
Python3
 **Example 1:** 

 **Input:**  s = "()"

 **Output:**  true

 **Example 2:** 

 **Input:**  s = "()[]{}"

 **Output:**  true

 **Example 3:** 

 **Input:**  s = "(]"

 **Output:**  false

 **Example 4:** 

 **Input:**  s = "([])"

 **Output:**  true

 **Example 5:** 

 **Input:**  s = "([)]"

 **Output:**  false

 

 **Constraints:** 

- 1 <= s.length <= 104
- s consists of parentheses only '()[]{}'.

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 19 MB (beats 91.85%)  
**Submitted:** 2026-11-30T09:10:47.779Z  

```py
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        close_to_open = {")":"(", "}":"{", "]":"["}
        
        for char in s:
            if char in close_to_open:
                top_element = stack.pop() if stack else "#"
                if close_to_open[char] != top_element:
                    return False
            else:
                stack.append(char)
            
        return not stack
```

---

[View on LeetCode](https://leetcode.com/problems/valid-parentheses/)