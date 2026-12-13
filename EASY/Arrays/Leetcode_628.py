"""
Problem: 628 - Maximum Product of Three Numbers
Platform: LeetCode
Difficulty: Easy

Topics:
- Array
- Sorting
- Greedy

Approach:
Single-pass tracking of three largest and two smallest values.

Time Complexity: O(n)
Space Complexity: O(1)

Key Insight:
The maximum product can come from either:
1. The three largest numbers.
2. The largest number and the two smallest numbers.

The second possibility matters because multiplying
two negative numbers produces a positive result.
"""

class Solution:
    def maximumProduct(self, nums):

        if len(nums) == 3:
            return nums[0] * nums[1] * nums[2]
        
        s1 = s2 = float("inf")
        l1 = l2 = l3 = -float("inf")

        for ele in nums:

            if ele > l1:
                l1, l2, l3 = ele, l1, l2

            elif ele > l2:
                l2, l3 = ele, l2

            elif ele > l3:
                l3 = ele

            if ele < s1:
                s1, s2 = ele, s1

            elif ele < s2:
                s2 = ele

        return max(l1*l2*l3, s1*s2*l1)
        