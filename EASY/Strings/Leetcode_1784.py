"""
LeetCode 1784 : Check if Binary String Has at Most One Segment of Ones

Category: String / String Traversal

Approach: Tracking Previously Encountered Characters

The solution uses a list to track distinct binary characters encountered during traversal.

Algorithm

1. Initialize an empty list `l` and a boolean variable `one_segment = True`.
2. Traverse the binary string character by character.
3. If the current character has not appeared before, append it to the list.
4. Otherwise, check whether the current character is `1` and the last stored character is `0`.
5. If both conditions are satisfied, a new segment of ones has started after a zero. Set `one_segment` to `False` and terminate the loop.
6. Return the boolean result.

Complexity Analysis

Let `n` be the length of the input string.

- Time Complexity: O(n) — Each character is visited at most once. List membership checks take O(1) because the list can contain at most two distinct characters.
- Auxiliary Space Complexity: O(1) — The list stores at most two elements, regardless of the input size.

Concepts Used

- String Traversal
- Conditional Logic
- Pattern Detection
- Early Termination
- Character Tracking

"""

class Solution:
    def checkOnesSegment(self, s: str) -> bool:

        l = []
        one_segment = True

        for b in s:
            
            if b not in l:
                l.append(b)

            else:
                if b == "1" and l[-1] == "0":
                    one_segment = False
                    break

        return one_segment
            


