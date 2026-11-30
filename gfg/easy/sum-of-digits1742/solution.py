class Solution:
    def sumOfDigits(self, n):
        # code here
     total=0
     while n>0:
         s=n%10
         total+=s
         n=n//10
     return(total)