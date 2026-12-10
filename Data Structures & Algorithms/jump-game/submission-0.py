from functools import cache

class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n = len(nums)

        @cache
        def solve(i):
            if i == n - 1:
                return True

            if i >= n:
                return False
            
            if nums[i] == 0:
                return False

            for val in range(1, nums[i] + 1):
                if solve(i+val):
                    return True

            return False
        
        return solve(0)