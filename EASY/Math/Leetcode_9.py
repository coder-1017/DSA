"""
Problem: 9 - Palindrome Number
Platform: LeetCode
Difficulty: Easy

Topics:
- Math
- Number Manipulation

Approach:
- Reverse Half of the Number
- Extract digits from the original number.
- Build the reversed second half.
- Compare the two halves to determine whether
  the number is a palindrome.

Time Complexity: O(log10(n))
Auxiliary Space Complexity: O(1)

Key Insight:
A palindrome reads identically from both directions.
There is no need to reverse the entire number.
Reversing only half is sufficient.

Special Cases:
- Negative numbers cannot be palindromes.
- Numbers ending in zero cannot be palindromes,
  except zero itself.
"""
class Solution:
    def isPalindrome(self, x: int) -> bool:
        
        if x < 0:
            return False

        rev = 0
        num = abs(x)
        wnum = x

        while num > 0:
            dig = num % 10
            rev = (rev*10) + dig
            num = num // 10

        if rev == wnum:
            return True
        else:
            return False