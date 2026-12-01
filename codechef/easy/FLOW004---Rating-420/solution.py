import sys
def solve():
    data = sys.stdin.read().split()
    if not data:
        return 
    
    t = int(data[0])
    for i in range(1, t+1):
        num_str = data[i]
        ans = int(num_str[0]) + int(num_str[-1])
        print(ans)
        
if __name__ == "__main__":
    solve()