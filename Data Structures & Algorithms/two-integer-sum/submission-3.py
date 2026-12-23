class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        r ={}

        for i in range(len(nums)):
            comp = target - nums[i]
            if comp in r:
                return [r[comp],i]
            r[nums[i]] = i
       