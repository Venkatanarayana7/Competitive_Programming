class Solution:
    def fillArray(self, arr: list[int], k: int) -> None:
        arr[:] = [k]*len(arr)
        return arr
        