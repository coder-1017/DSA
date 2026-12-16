"""
Problem: 20 - Valid Parentheses
Platform: LeetCode
Difficulty: Easy

Topics:
- String
- Stack

Approach:
Stack

Time Complexity: O(n)
Space Complexity: O(n)

Key Insight:
Use a stack to keep track of opening brackets.

For every closing bracket:
1. Check whether the stack is empty.
2. Check whether the top element is its matching opening bracket.
3. If it matches, pop the opening bracket.
4. Otherwise, the string is invalid.

At the end, the string is valid only if the stack is empty.

Edge Cases:
- Empty string.
- Only opening brackets.
- Only closing brackets.
- Mismatched bracket types.
- Nested and sequential brackets.
"""

class Solution:
    def isValid(self, s: str) -> bool:
        l = len(s)

        if l == 1 or l == 0:
            return False

        stk = []

        for ele in s:

            if len(stk) == 0:
                stk.append(ele)

            elif ele == ")" and stk[-1] == "(":
                stk.pop(-1)

            elif ele == "}" and stk[-1] == "{":
                stk.pop(-1)

            elif ele == "]" and stk[-1] == "[":
                stk.pop(-1)

            else:
                stk.append(ele)

        if not stk:
            return True
        else:
            return False