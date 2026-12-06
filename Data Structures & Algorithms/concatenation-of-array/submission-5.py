class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n=len(nums)
        l=[0]*2*len(nums)
        for i in range(len(nums)):
            l[i]=l[n+i]=nums[i]
        return l