"""
Problem: 1 - Two Sum
Platform: LeetCode
Difficulty: Easy

Topics:
- Array
- Hash Table

Approach:
Hash Map

Time Complexity: O(n)
Space Complexity: O(n)

Key Insight:
For every element, calculate its complement
(target - current number).

Check whether the complement already exists
in the hash map. If it does, return the two indices.
Otherwise, store the current number and its index.

Edge Cases:
- Two numbers with the same value.
- Negative numbers.
- Target involving zero.
"""

class Solution:
    def twoSum(self, nums, target: int):
        
        d = {}
        l = len(nums)
        start = 0

        while start < l:

            if nums[start] not in d:
                d[nums[start]] = start

            if target - nums[start] in d and d[target - nums[start]] != start:
                return [d[target - nums[start]], start]

            start += 1