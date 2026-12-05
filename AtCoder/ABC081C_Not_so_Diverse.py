import sys
from collections import Counter

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    k = int(data[1])
    a = data[2:]

    counts = sorted(Counter(a).values(), reverse=True)
    result = sum(counts[k:])
    print(result)

if __name__ == '__main__':
    solve()