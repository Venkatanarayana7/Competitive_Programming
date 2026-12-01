x_str, y_str = input().split()
x ,y = int(x_str), float(y_str)
if x % 5 == 0:
    if y >= x + 0.50:
        balance = y-x-0.50
    else:
        balance = y
        
else:
    balance = y
    
    
print(f"{balance:.2f}")