import sys
import math

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    N = int(input_data[0])
    Y = int(input_data[1])
    for x in range(N + 1):
        for y in range(N + 1 - x):
            z = N - x - y
            if 10000 * x + 5000 * y + 1000 * z == Y:
                print(f"{x} {y} {z}")
                return
    print("-1 -1 -1")

if __name__ == '__main__':
    main()
