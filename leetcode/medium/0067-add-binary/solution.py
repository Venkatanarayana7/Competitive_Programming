class Solution:

    def addBinary(self, a: str, b: str) -> str:
        sum_n= bin(int(a, 2) + int(b, 2))
        return sum_n[2:]