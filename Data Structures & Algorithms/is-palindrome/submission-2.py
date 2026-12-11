class Solution:
    def isPalindrome(self, s: str) -> bool:
        if len(s)<=1:
            return True
        s = "".join(c.lower() for c in s if c.isalnum())
        print(s)
        l=0
        r=len(s)-1
        while l<r:
            if s[l]==s[r]:
                l+=1
                r-=1
            else:
                return False
        return True