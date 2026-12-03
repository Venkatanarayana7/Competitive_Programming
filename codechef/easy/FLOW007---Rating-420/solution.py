import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    t = int(input_data[0])
    for i in range(1, t+1):
        n_str = input_data[i]
        reversed_num = int(n_str[::-1])
        print(reversed_num)
    
    
    
if __name__ == '__main__':
    solve()