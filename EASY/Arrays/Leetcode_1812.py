"""
Intuition

A chessboard follows an alternating coloring pattern, where adjacent squares have opposite colors.
The color of a square can be determined using its column character and row number.
Columns a, c, e, and g follow one coloring pattern.
Columns b, d, f, and h follow the opposite pattern.
The row number's parity (even or odd) determines whether the square is white or black within that column pattern.

Algorithm

Extract the column character and row number from the input coordinate.
Check whether the column belongs to the group a, c, e, g.
If it does:
    An even row number indicates a white square.
    An odd row number indicates a black square.

Otherwise:
    An even row number indicates a black square.
    An odd row number indicates a white square.

Return the resulting Boolean value.

Complexity Analysis

Time Complexity: O(1) — Only a fixed number of character checks and arithmetic operations are performed.
Space Complexity: O(1) — Only a constant amount of auxiliary space is used.

Concepts Used

- Conditional Statements
- String Indexing
- Parity Checking (Even/Odd)
- Mathematical Observation
"""

class Solution:
    def squareIsWhite(self, coordinates: str) -> bool:
        
        l = coordinates


        if l[0] in ["a", "c", "e", "g"]:
            if int(l[1])%2 == 0:
                return True
            else:
                return False

        else:
            if int(l[1])%2 == 0:
                return False
            else:
                return True