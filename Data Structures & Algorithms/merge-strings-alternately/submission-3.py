class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l=[]
        i=0
        while i<min(len(word1),len(word2)):
            l.append(word1[i])
            l.append(word2[i])
            i+=1
        l.extend(word1[i:])
        l.extend(word2[i:])
        return "".join(l)
        
