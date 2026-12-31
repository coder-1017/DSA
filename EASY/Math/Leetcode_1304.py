"""
1304. Find N Unique Integers Sum up to Zero

## Approach: Mathematical Construction

Use the mathematical property that a positive integer and its negative counterpart cancel each other out.
                                    x + (-x) = 0

The implementation handles even and odd values of `n` separately.

### Algorithm

Case 1: Even n

1. Start with an empty list.
2. Generate a positive and negative integer pair using `n // 2` and `-(n // 2)`.
3. Decrease `n` by 2 after generating each pair.
4. Continue until all required elements are generated.

Case 2: Odd n

1. Add `0` to the list.
2. Initialize a counter and a positive integer `k` to track the number of generated elements.
3. Generate pairs of positive and negative integers, starting from `1`.
4. Increment `k` after every pair until exactly `n` elements are generated.

Complexity Analysis

- Time Complexity: O(n) — Each element is generated exactly once.
- Auxiliary Space Complexity: O(n) — The output list stores n elements.

## Concepts Used

- Mathematical Construction
- Arrays / Lists
- Positive and Negative Number Pairs
- Conditional Logic
"""

class Solution:
    def sumZero(self, n: int) -> list[int]:
        
        if n == 1:
            return [0]

        l = []

        if n%2 == 0:

            while n > 0:
                l.extend([n//2, -(n//2)])
                n -= 2

        else:

            k = 0
            l.append(k)
            c = 1

            while c <= n-2:
                k+=1
                l.extend([k,-k])
                c += 2

        return l
