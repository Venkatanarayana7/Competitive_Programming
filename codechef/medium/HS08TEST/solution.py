import sys
def solve():
    data = sys.stdin.read().split()
    if not data:
        return 
    
    x = int(data[0])
    y = float(data[1])
    
    if x % 5 == 0 and x + 0.50 <= y:
        y -= (x+0.50)
    
    print(f"{y:.2f}")
    
if __name__ == "__main__":
    solve()
    