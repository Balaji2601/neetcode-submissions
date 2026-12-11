class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        maxReachable = 0
        for i in range(n):
            if i > maxReachable:
                return False
            maxReachable = max(maxReachable, i + nums[i])
        return True
            