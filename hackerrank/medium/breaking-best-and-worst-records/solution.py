#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'breakingRecords' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts INTEGER_ARRAY scores as parameter.
#

def breakingRecords(scores):
    # Write your code here
    high, high_records = scores[0], 0
    low , low_records = scores[0], 0
    for i in range(1, len(scores)):
        if scores[i] > high:
            high = scores[i]
            high_records += 1
        elif scores[i] < low:
            low = scores[i]
            low_records += 1
    return [high_records, low_records]
if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    scores = list(map(int, input().rstrip().split()))

    result = breakingRecords(scores)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
