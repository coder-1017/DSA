"""
Problem: 7 - Reverse Integer
Platform: LeetCode
Difficulty: Medium

Topics:
- Math
- Number Manipulation

Approach:
- Digit Extraction and Reversal
- Extract the last digit using modulo.
- Append the extracted digit to the reversed number.
- Remove the last digit from the original number.
- Handle negative numbers and 32-bit integer overflow.

Time Complexity: O(log10(|x|))
Auxiliary Space Complexity: O(1)

Key Insight:
The last digit of a number can be extracted using x % 10.
The remaining number can be obtained using x // 10.
Repeatedly extracting and appending digits reverses the number.

Special Cases:
- Negative numbers must retain their sign.
- Reversed values outside the signed 32-bit integer
  range must return 0.
"""

class Solution:
    def reverse(self, x: int) -> int:
        
        if x == 0:
            return 0

        sign = -1 if x < 0 else 1

        wnum = abs(x)
        rev = 0

        while wnum > 0:
            dig = wnum % 10
            rev = (rev*10) + dig
            wnum = wnum // 10

        ans = rev * sign

        if ans < -(2**31) or ans > (2**31 - 1):
            return 0
        else:
            return ans
