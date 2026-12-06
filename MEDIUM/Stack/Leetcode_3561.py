"""
Problem: Resulting String After Adjacent Removals
Platform: LeetCode
Difficulty: Medium

Topics:
- String
- Stack

Approach:
- Stack-based character processing
- Compare the current character with the top of the stack.
- If they are circularly adjacent alphabet characters,
  remove the stack's top element.
- Otherwise, push the current character.

Time Complexity: O(n)
Auxiliary Space Complexity: O(n)

Key Insight:
A stack maintains the characters that have survived
processing. After a cancellation, the newly exposed
stack top is automatically checked against the next
character.
"""

class Solution:
    def resultingString(self, s: str) -> str:
        
        start = 0
        stk = []

        while start < len(s):

            if not stk: 
                stk.append(s[start])
                start += 1
                continue
                
            if (abs(ord(stk[-1]) - ord(s[start])) == 1) or (stk[-1] == "a" and s[start] == "z") or (s[start] == "a" and stk[-1] == "z") :
                stk.pop(-1)
                start += 1

            else:
                stk.append(s[start])
                start += 1

        return "".join(stk)
        