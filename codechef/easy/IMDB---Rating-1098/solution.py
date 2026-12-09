import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return 
    
    t = int(input_data[0])
    index = 1
    
    for _ in range(t):
        n = int(input_data[index])
        x = int(input_data[index + 1])
        index += 2
        
        max_rating = 0
        
        for _ in range(n):
            s = int(input_data[index])
            r = int(input_data[index+1])
            index += 2
            
            if s <= x:
                if r > max_rating:
                    max_rating = r
                    
        print(max_rating)
            
            
if __name__ == '__main__':
    solve()
            
            