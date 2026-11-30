# cook your dish here
def traingle():
    a, b, c = map(int, input().split())
    if (a+b+c) == 180:
        print("YES")
    else:
        print("NO")
    
    
n = int(input())
for i in range(n):
    traingle()