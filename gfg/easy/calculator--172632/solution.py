class Solution:
    def calculate(self, a: int, b: int, optr: int) -> None:
        # code here
        match optr:
            case 1:
                print(a+b, end="")
            case 2:
                print(a-b, end="")
            case 3:
                print(a*b, end="")
            case _:
                print("Invalid Input", end="")