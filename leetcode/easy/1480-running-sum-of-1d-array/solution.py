class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        sum = nums[0]
        r_sum = [sum]
        for i in range(1, len(nums)):
            sum += nums[i]
            r_sum.append(sum)
        return r_sum

