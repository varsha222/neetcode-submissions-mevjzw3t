class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left=0
        map=set()
        maxln=0
        for right in range(len(s)):
            while s[right] in map:
                map.remove(s[left])
                left+=1
            map.add(s[right])
            maxln=max(maxln,right-left+1)
        return maxln
