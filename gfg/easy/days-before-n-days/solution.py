class Solution:
    def nthDay(self, d: int, n: int) -> int:
        """ code here """
        days = [0, 1, 2, 3, 4, 5, 6]
        index = (d-n)%7
        return days[index]