"""
Problem: 485 - Max Consecutive Ones
Platform: LeetCode
Difficulty: Easy

Topics:
- Array
- Counting
- Traversal

Approach:
- Linear Traversal
- Maintain a counter for consecutive 1s.
- Reset the counter whenever a 0 is encountered.
- Maintain the maximum consecutive count.

Time Complexity: O(n)
Auxiliary Space Complexity: O(1)

Key Insight:
A single traversal is sufficient to find the
maximum sequence of consecutive 1s. There is
no need to store the positions of individual 1s.
"""

class Solution:
    def findMaxConsecutiveOnes(self, nums) -> int:
        mx_cnt = 0
        cnt = 0

        for ele in nums:
            if ele == 1:
                cnt += 1

                if cnt > mx_cnt:
                    mx_cnt = cnt
            
            else:
                cnt = 0

        return mx_cnt

            


            

        