class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        best = nums[0]
        current = 0
        for num in nums:
            current += num
            if num > current:
                current = num
            best = max(current, best)
            
        return best