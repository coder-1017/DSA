"""
Problem: 35 - Search Insert Position
Platform: LeetCode
Difficulty: Easy

Topics:
- Array
- Binary Search

Approach:
Binary Search

Time Complexity: O(log n)
Space Complexity: O(1)

Key Insight:
If the target exists, return its index.
Otherwise, return the position where it can be
inserted while maintaining sorted order.
"""

class Solution:
    def searchInsert(self, nums, target: int) -> int:

        left = 0
        right = len(nums) - 1

        while left <= right:

            mid = (left + right)//2

            if nums[mid] == target:
                return mid

            elif nums[mid] < target:
                left = mid + 1

            else:
                right = mid - 1

        return left 