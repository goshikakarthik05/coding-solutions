# Inverted Right Angle Triangle Pattern

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer n, the task is to print an inverted right-angled triangle pattern using the   * character. The pattern contains n rows, with the first row containing n stars and each subsequent row containing one fewer star.

 **Examples:** 

```
Input: n = 5
Output:
  *
  
*** 
**
*
Explanation: Length of perpendicular and base of triangle is 5.
```

```
Input: n = 3
Output:
*** 
** 
*
Explanation: Length of perpendicular and base of triangle is 3.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-11-30T12:48:05.961Z  

```py
class Solution:
    def rightPattern(self, n: int) -> None:
        # code here
        for i in range (n):
            for j in range(n-i):
                print("*",end="")
            print()
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/inverted-right-angletriangle-1605691171--104349/1)