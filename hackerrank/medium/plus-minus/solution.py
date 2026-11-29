#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'plusMinus' function below.
#
# The function accepts INTEGER_ARRAY arr as parameter.
#

def plusMinus(arr):
    length = len(arr)
    p, n, z = (0,0,0)
    for i in range(length):
        if arr[i] == 0:
            z += 1
        elif arr[i] > 0:
            p += 1
        else:
            n += 1
    np = float(round(n/length, 6))
    pp = float(round(p/length, 6))
    zp = float(round(z/length, 6))
    print(pp)
    print(np)
    print(zp)
    
if __name__ == '__main__':
    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    plusMinus(arr)
