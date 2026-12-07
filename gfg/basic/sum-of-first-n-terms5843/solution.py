class Solution:
    def sumOfSeries(self, n: int) -> int:
        #code here
        t=0
        for i in range(1,n+1):
          rt=i**3
          t+=rt
        return(t)