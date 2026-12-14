class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [1]*n

        for i in range(n):
            for j in range(0,i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[j]+1, dp[i])
                
        return max(dp)