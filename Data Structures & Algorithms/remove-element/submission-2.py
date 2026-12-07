class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        res=[]
        for i in range(len(nums)):
            if nums[i]!=val:
                res.append(nums[i])
        for j in range(len(res)):
            nums[j]=res[j]
        return len(res)
        