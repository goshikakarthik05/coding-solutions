class Solution:
    def factorial(self, n: int) -> int:
        # code here
        nt=1
        for i in range(1,n+1):
            nt*=i
        return(nt)
            