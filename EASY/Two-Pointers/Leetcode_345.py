"""
345. Reverse Vowels of a String

Approach: Two Pointers

Use two pointers to traverse the string from opposite ends and identify vowels that need to be swapped.

Since Python strings are immutable, convert the input string into a list to perform in-place character swaps.

Algorithm

1. Convert the input string into a list of characters.
2. Initialize `left` to `0` and `right` to `len(s) - 1`.
3. Continue while `left <= right`:
   - If both pointed characters are vowels, swap them and move both pointers inward.
   - If the left character is a vowel but the right character is not, decrement `right`.
   - Otherwise, increment `left`.
4. Join the modified character list and return the resulting string.

Complexity Analysis

- Time Complexity:O(n) — Both pointers traverse the string at most once.
- Auxiliary Space Complexity: O(n) — The character list requires additional space proportional to the input length.

Concepts Used

- Two Pointers
- String Manipulation
- Character Swapping
- Array Traversal

"""

class Solution:
    def reverseVowels(self, s: str) -> str:
        
        l = len(s)
        st = list(s)
        left = 0
        right = l - 1

        while left <= right:

            if st[left] in "aeiouAEIOU" and st[right] in "aeiouAEIOU":
                st[left], st[right] = st[right], st[left]
                right -= 1
                left += 1
            
            elif st[left] in "aeiouAEIOU" and st[right] not in "aeiouAEIOU":
                right -= 1

            else:
                left += 1

        return "".join(st)