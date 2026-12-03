class Solution:
    def decrementArray(self, arr: list[int], n: int) -> list[int]:
        # code here
        for i, num in enumerate(arr):
            arr[i] = num-1
        return arr