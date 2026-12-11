
"""
Problem: 58 - Length of Last Word
Platform: LeetCode
Difficulty: Easy

Topics:
- String
- String Traversal

Approach:
- Reverse Traversal
- Start traversing the string from the end.
- Skip trailing whitespace.
- Count characters until the next whitespace
  or the beginning of the string.

Time Complexity: O(n)
Auxiliary Space Complexity: O(1)

Key Insight:
The last word can be identified by traversing
the string backwards. Trailing spaces are skipped
before counting the characters of the last word.
"""

class Solution:
    def lengthOfLastWord(self, s: str) -> int:

        st = s.strip()
        l = st.split()

        return len(l[-1])
