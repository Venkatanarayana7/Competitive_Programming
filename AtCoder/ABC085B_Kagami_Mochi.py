import sys

def solve_b():
    N = int(sys.stdin.readline())

    mochi_sizes = set(int(sys.stdin.readline() for _ in range(N)))
    print(len(mochi_sizes))

if __name__ == '__main__':
    solve_b()