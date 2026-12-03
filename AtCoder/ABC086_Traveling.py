import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return 

    n = int(input_data[0])
    curr_t = 0
    curr_x = 0
    curr_y = 0

    index = 1
    for _ in range(n):
        next_t = int(input_data[index])
        next_x = int(input_data[index+1])
        next_y = int(input_data[index+2])
        index += 3

        dt = next_t - curr_t
        dist = abs(next_x - curr_x) + abs(next_y - curr_y)
        if dist > dt or (dt-dist) % 2!= 0:
            print("No")
            return
        curr_t, curr_x, curr_y = next_t, next_x, next_y
    print("Yes")

if __name__ == '__main__':
    solve()