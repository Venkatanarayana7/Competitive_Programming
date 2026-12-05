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
            