class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixsum=0
        map={0:1}
        res=0
        for num in nums:
                prefixsum+=num
                if prefixsum-k in map:
                    res+=map[prefixsum-k]
                if prefixsum in map:
                    map[prefixsum]+=1
                else:
                    map[prefixsum]=1
     
        return res        
           
        