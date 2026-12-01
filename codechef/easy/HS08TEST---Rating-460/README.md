# HS08TEST - Rating 460

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

### ATM

Pooja would like to withdraw X US Dollar from an ATM. The cash machine will only accept the transaction if X is a multiple of 5, and Pooja's account balance has enough cash to perform the withdrawal transaction (including bank charges). For each successful withdrawal the bank charges 0.50 US Dollar.

Calculate Pooja's account balance after an attempted transaction.

### Input Format

Each input contains 2 numbers $X$ and $Y$.
$X$ is the amount of cash which Pooja wishes to withdraw.
$Y$ is Pooja's initial account balance.

### Output Format

Output the account balance after the attempted transaction, given as a number with two digits of precision. If there is not enough money in the account to complete the transaction, output the current bank balance.

### Constraints
- $0 \lt X \leq 2000$ - the amount of cash which Pooja wishes to withdraw.
- $0 \leq Y \leq 2000$ with two digits of precision - Pooja's initial account balance.
### Sample 1:
Input
Output

```
30 120.00
```

```
89.50
```

### Explanation:

Example - Successful Transaction

### Sample 2:
Input
Output

```
42 120.00

```

```
120.00
```

### Explanation:

Example - Incorrect Withdrawal Amount (not multiple of 5)

### Sample 3:
Input
Output

```
300 120.00
```

```
120.00
```

### Explanation:

Example - Insufficient Funds

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-01T09:19:56.380Z  

```py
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
```

---

[View on CodeChef](https://www.codechef.com/problems/HS08TEST)