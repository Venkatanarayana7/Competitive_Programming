# Symmetric Tree

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given the `root` of a binary tree,  *check whether it is a mirror of itself*  (i.e., symmetric around its center).

 

 **Example 1:** 

```
Input: root = [1,2,2,3,4,4,3]
Output: true

```

 **Example 2:** 

```
Input: root = [1,2,2,null,3,null,3]
Output: false

```

 

 **Constraints:** 

- The number of nodes in the tree is in the range [1, 1000].
- -100 <= Node.val <= 100

 

 **Follow up:**  Could you solve it both recursively and iteratively?

## Solution

**Language:** Python  
**Runtime:** 1 ms (beats 17.96%)  
**Memory:** 19.2 MB (beats 57.52%)  
**Submitted:** 2026-12-10T16:58:06.095Z  

```py
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        if root is None:
            return True
        return self.isMirror(root.left, root.right)
        
    def isMirror(self, t1, t2):
        if t1 is None and t2 is None:
            return True

        if t1 is None or t2 is None:
            return False
        return (t1.val == t2.val and self.isMirror(t1.left, t2.right) and self.isMirror(t1.right, t2.left))


```

---

[View on LeetCode](https://leetcode.com/problems/symmetric-tree/)