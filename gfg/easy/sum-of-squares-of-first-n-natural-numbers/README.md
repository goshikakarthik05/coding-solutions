# Sum of Squares of  n Natural

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer  **n.**  The task is to calculate the sum of the squares of the first   **n**  natural numbers.

 **Examples:** 

```
Input: n = 2
Output: 5
Explanation: 12 + 22 = 5
```

```
Input: n = 3
Output: 14
Explanation: 12 + 22 + 32 = 14
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-29T05:51:08.484Z  

```py
class Solution:
    # Function to calculate the sum of squares of first 'number' natural numbers
    def sumOfSquares(self, number):
        # code here
       total=0
       for i in range(1,number+1):
          ri=i**2 
          total +=ri
    
        
       return (total)
           
           
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/sum-of-squares-of-first-n-natural-numbers/1)