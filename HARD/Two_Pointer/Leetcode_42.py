"""
Problem: 42 - Trapping Rain Water
Platform: LeetCode
Difficulty: Hard

Topics:
- Array
- Two Pointers
- Greedy
- Running Maximum

Approach:
Two Pointer Approach

Time Complexity: O(n)
Space Complexity: O(1)

Key Insight:
Process the side with the smaller boundary because
it determines the maximum water that can be trapped
at that position.
"""

class Solution:
    def trap(self, height: list[int]) -> int:

        left = 0
        right = len(height)-1
        leftMax = 0
        rightMax = 0
        water = 0

        while left != right:

            if height[left] <= height[right]:
                if leftMax < height[left]:
                    leftMax = height[left]
                else:
                    water += leftMax - height[left] 

                left += 1

            else:
                if rightMax < height[right]:
                    rightMax = height[right]
                else:
                    water += rightMax - height[right]

                right -= 1

        return water 

            