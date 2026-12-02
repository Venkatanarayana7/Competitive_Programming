class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        indices = []
        for i in range(len(haystack)):
            if haystack.startswith(needle, i):
                indices.append(i)

        if indices:
            return indices[0]
        else:
            return -1
        