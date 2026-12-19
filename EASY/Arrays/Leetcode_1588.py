"""
Problem: 1588 - Sum of All Odd Length Subarrays
Platform: LeetCode
Difficulty: Easy

Topics:
- Array
- Prefix Sum
- Combinatorics

Approach:
Rather than finding every odd length sub array I have found the total number of sub arrays containing each element. Half of those subarrays are going to be odd length and the other half even. Then the contribution of each element in their corresponding odd sub arrays is added to the total sum and returned. 

Time Complexity:
O(n)

Space Complexity:
O(1)

Key Insight:
Calculate the sum of all contiguous subarrays
whose lengths are odd.

Edge Cases:
- Single-element array.
- Array containing only one element.
- Array containing negative numbers.
- Array containing zeroes.
"""

class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        
        #Contribution Technique

        if len(arr) < 3:
            return sum(arr)

        l = len(arr)
        s = 0

        for i in range(l):

            start = i + 1
            end = l - i

            total_subarrays = start * end
            total_odd_subarrays = (total_subarrays+1)//2

            s += arr[i] * total_odd_subarrays

        return s