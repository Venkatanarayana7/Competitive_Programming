import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return 
    t = int(input_data[0])
    index = 1
    for _ in range(t):
        d = int(input_data[index])
        l = int(input_data[index + 1])
        r = int(input_data[index + 2])
        index += 3
        if d < l:
            print("Too Early")
        elif d > r:
            print("Too Late")
        else:
            print("Take second dose now")
    
if __name__ == '__main__':
    solve()