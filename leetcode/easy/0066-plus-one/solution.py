class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        num = 0
        for i in range(0, len(digits)):
            num += (10**i)*digits[-i-1]
        num += 1
        result = [int(digit) for digit in str(num)]
        return result