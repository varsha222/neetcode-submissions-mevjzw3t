class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        freq={}
        n=len(nums)//3
        res=[]
        for num in nums:
            if num in freq:
                freq[num]+=1
            else:
                freq[num]=1
        
        for key,value in freq.items():
            if value>n:
                res.append(key)
        return res



        