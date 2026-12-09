class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res=[]
        leftprod=[1]*len(nums)
        rightprod=[1]*len(nums)
        leftprod[0]=1
        rightprod[len(nums)-1]=1

        for i in range(1,len(nums)):
            leftprod[i]=leftprod[i-1]*nums[i-1]
        for j in range(len(nums)-2,-1,-1):
            rightprod[j]=nums[j+1]*rightprod[j+1]
        for i in range(len(nums)):
            res.append(leftprod[i]*rightprod[i])
        return res