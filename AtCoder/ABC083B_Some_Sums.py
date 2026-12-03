import sys

def main():
    N, A, B = map(int, sys.stdin.readline().split())
    total_sum = 0
    for num in range(1, N+1):
        digit_sum = 0
        for digit in str(num):
            digit_sum += int(digit)
        if A<= digit_sum <= B:
            total_sum += num

    print(total_sum)

if __name__ == '__main__':
    main()