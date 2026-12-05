"""
Problem: 32 - Longest Valid Parentheses
Platform: LeetCode
Difficulty: Hard

Topics:
- String
- Stack
- Dynamic Programming

Approach:
Stack-based Approach

Time Complexity: O(n)
Space Complexity: O(n)

Key Insight:
Use a stack to track indices of unmatched parentheses.
A base index acts as a boundary for calculating the
length of valid parentheses substrings.

When a closing parenthesis matches an opening one,
calculate the current valid substring length using
the difference between the current index and the
index at the top of the stack.
"""
class Solution:
    def longestValidParentheses(self, s: str) -> int:
        
        if len(s) < 2:
            return 0

        
        stk = [-1]
        cur_len = 0
        length = 0

        for p in range(len(s)):

            if s[p] == "(":
                stk.append(p)


            else:
                if len(stk) > 1 and s[stk[-1]] == "(":
                    stk.pop(-1)
                    cur_length = p - stk[-1]
                    length = max(length, cur_length)

                else:
                    stk.pop(-1)
                    stk.append(p)
                
        return length