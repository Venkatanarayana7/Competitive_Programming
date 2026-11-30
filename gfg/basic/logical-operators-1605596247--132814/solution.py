x = input().strip().lower() == "true"
y = input().strip().lower() == "true"

p, q, r, s = (x and y, x or y, not x, not y)

print(f"{str(p).lower()} {str(q).lower()} {str(r).lower()} {str(s).lower()}",
      end="")
