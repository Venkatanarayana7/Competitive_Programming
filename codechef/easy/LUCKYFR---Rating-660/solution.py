import sys

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    
    t = int(data[0])
    for i in range(1, t+1):
        c = data[i].count('4')
        sys.stdout.write(str(c) + '\n')
    
    
    
if __name__ == '__main__':
    solve()
