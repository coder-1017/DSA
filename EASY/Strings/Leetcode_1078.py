"""
Problem: 1078 - Occurrences After Bigram
Platform: LeetCode
Difficulty: Easy

Topics:
- String
- String Manipulation

Approach:
Split the input string into a list of words.
Use two pointers to traverse consecutive pairs
of words and check whether they match the given
first and second words.

If both words match, append the next word to the
output list.

Time Complexity: O(n)
Space Complexity: O(n)

Key Insight:
A valid occurrence is a sequence of three
consecutive words where the first two words
match the given bigram.

Edge Cases:
- Text contains fewer than three words.
- Multiple occurrences of the same bigram.
- No matching occurrences.
- Matching bigram appears at the end.
"""

class Solution:
    def findOcurrences(self, text: str, first: str, second: str):
        
        st = text.split()

        ptr1 = 0
        ptr2 = 1
        l = len(st)

        if l < 3:
            return None

        op = []

        while ptr2 < (l-1):

            if st[ptr1] == first and st[ptr2] == second:
                op.append(st[ptr2+1])

            ptr2+=1
            ptr1+=1

        return op