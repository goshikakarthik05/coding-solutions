class Solution:
	def reverseDigits(self, n):
		# Code here
		total=0
		while n>0:
		    s=n%10
		    total=total*10+s
		    n=n//10
		 
		return(total)
		 