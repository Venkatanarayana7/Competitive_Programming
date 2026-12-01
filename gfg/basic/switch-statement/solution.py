n = int(input())

# code here
match n:
    case 1: 
        print("Stop")
    case 2:
        print("Standby")
    case 3:
        print("Go")
    case _:
        print("Unknown")