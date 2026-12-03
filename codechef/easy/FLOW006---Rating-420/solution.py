import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    t = int(input_data[0])
    
    for i in range(1, t+1):
        n_str = input_data[i]
        digit_sum = sum(int(digit) for digit in n_str)
        print(digit_sum)
if __name__ == '__main__':
    solve()