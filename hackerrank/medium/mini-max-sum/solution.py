#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'miniMaxSum' function below.
#
# The function accepts INTEGER_ARRAY arr as parameter.
#
def miniMaxSum(arr):
    nums = sorted(arr)
    length = len(nums)
    tsum = 0
    for i in range(length):
        tsum += nums[i]
    mins = tsum - nums[length-1]
    maxs = tsum - nums[0]

    print(mins, maxs)
    
    
    

if __name__ == '__main__':

    arr = list(map(int, input().rstrip().split()))

    miniMaxSum(arr)
