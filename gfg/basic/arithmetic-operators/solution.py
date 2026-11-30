x = int(input())
y = int(input())

p, q, r = (x+y, x-y, x*y)
if y != 0:
    s, t, u = x/y, x//y, x%y

print(p, q, r, f"{s:.3f}", t, u, end="")