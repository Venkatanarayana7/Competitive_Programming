class Solution:
    def arrayTraversalReverse(self, arr, n):
        i = len(arr) -1
        while i >= 0:
            print(arr[i], end=" ")
            i-=1
            