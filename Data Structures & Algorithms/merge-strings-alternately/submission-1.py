class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n, m = len(word1), len(word2)
        i = j = 0
        res = ''
        while i < n and j < m:
            res += word1[i]
            res += word2[j]
            i += 1
            j += 1
        
        if i < n:
            res += word1[i:]
        
        if j < m:
            res += word2[j:]
        
        return res

