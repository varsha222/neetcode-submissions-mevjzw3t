class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        n=len(strs)
        strs.sort()
        cnt=""
        for i in range(len(strs[0])):
            if strs[0][i]==strs[n-1][i]:
                cnt+=strs[0][i]
            else:
                break
        return cnt

        