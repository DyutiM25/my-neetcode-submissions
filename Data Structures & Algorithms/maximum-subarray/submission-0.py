class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        maxSum = max(nums)
        s = 0
        for i in range(n):
            s = s + nums[i]
            maxSum = max(maxSum, s)
            
            if s < 0:
                s = 0
        
        return maxSum