class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        l=len(nums)//2
        map={}
        for num in nums:
            if num not in map:
                map[num]=1
            else:
                map[num]+=1

        for num in map:
            if map[num]>l:
                return num
                

        
