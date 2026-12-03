import sys

def solve():
    data = sys.stdin.read().split()
    if not data:
        return
    s = data[0]
    i = len(s)
    while i > 0:
        if i >= 5 and s[i-5:i] == "dream":
            i -= 5
        elif i >= 7 and s[i-7:i] == "dreamer":
            i -= 7
        elif i >= 5 and s[i-5:i] == "erase":
            i -= 5
        elif i >= 6 and s[i-6:i] == "eraser":
            i -=6
        else:
            sys.stdout.write("NO\n")
            return
    sys.stdout.write("YES\n")
        
if __name__ == '__main__':
    solve()