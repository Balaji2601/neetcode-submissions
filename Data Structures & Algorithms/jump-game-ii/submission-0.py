from functools import cache

class Solution:
    def jump(self, nums: list[int]) -> int:
        n = len(nums)
        
        @cache
        def solve(i):
            if i == n-1:
                return 0
            
            if i >= n:
                return float("inf")
            
            ans = float("inf")
            for v in range(1,nums[i]+1):
                if i + v < n:
                    ans = min(1 + solve(i + v), ans)
            return ans
        
        return solve(0)