"""
# LeetCode 3274 — Check if Two Chessboard Squares Have the Same Color

**Difficulty:** Easy

## Approach: ASCII Conversion + Parity Checking

### Intuition

A chessboard follows an alternating coloring pattern. Every square can be represented using its column and row coordinates.
The key observation is that squares with the same parity of (column + row) have the same color.
Since the column is represented by a character (`a` to `h`), we first convert it into its corresponding numerical position using Python's `ord()` function.

### Algorithm

1. Convert the first coordinate's column character into its numerical position:
   - `ord(coordinate1[0]) - 96`
2. Convert the second coordinate's column character similarly.
3. Extract the row numbers from both coordinates.
4. Calculate the sum of the column position and row number for each coordinate.
5. Check whether both sums have the same remainder when divided by 2.
6. If their parities match, return `True`; otherwise, return `False`.

### Complexity Analysis

- Time Complexity: O(1) — Only a fixed number of character conversions, arithmetic operations, and comparisons are performed.
- Space Complexity: O(1) — Only a constant amount of auxiliary space is used.

### Concepts Used

- ASCII Character Conversion (`ord()`)
- String Indexing
- Mathematical Parity
- Modular Arithmetic
- Conditional Logic
"""

class Solution:
    def checkTwoChessboards(self, coordinate1: str, coordinate2: str) -> bool:
        
        int1 = ord(coordinate1[0])-96
        int2 = ord(coordinate2[0])-96

        if (int1 + int(coordinate1[1]))%2 == (int2 + int(coordinate2[1]))%2:
            return True

        else:
            return False