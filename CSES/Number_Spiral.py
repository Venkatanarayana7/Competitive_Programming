import sys

def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    
    t = int(data[0])
    out = []
    idx = 1
    
    for _ in range(t):
        y = int(data[idx])
        x = int(data[idx + 1])
        idx += 2
        
        if y > x:
            if y % 2 == 0:
                ans = y * y - x + 1
            else:
                ans = (y - 1) * (y - 1) + x
        else:
            if x % 2 == 1:
                ans = x * x - y + 1
            else:
                ans = (x - 1) * (x - 1) + y
                
        out.append(str(ans))
        
    sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    solve()
