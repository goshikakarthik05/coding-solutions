class Solution:
    def rightPattern(self, n: int) -> None:
        # code here
        for i in range (n):
            for j in range(n-i):
                print("*",end="")
            print()