class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        map = {}

        for i in range(len(nums)):
            if nums[i] in map:
                map[nums[i]]+=1
            else:
                map[nums[i]]=1

        m=len(nums)//2

        for key in map:
            if map[key]>m:
                return key
