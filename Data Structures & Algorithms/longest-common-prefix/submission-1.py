class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        common = strs[0]
        for s in strs[1:]:
            m = len(s)
            i = 0
            while i < m and i < len(common):
                if s[i] == common[i]:
                    i += 1
                else:
                    break
            common = common[:i]
        
        return common
            


