class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s_nums = set(nums)

        longest = 0
        mlong = 0
        for num in s_nums:
            if num-1 not in s_nums:
                longest = 1
                key = num
                while key+1 in s_nums:
                    longest+=1
                    key+=1
                mlong = max(mlong,longest)
            
        return mlong
