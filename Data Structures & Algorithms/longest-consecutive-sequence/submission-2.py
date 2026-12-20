class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        dic = {}
        best = 0
        for num in nums:
            if num in dic:
                continue
            l = dic.get(num-1,0)
            r = dic.get(num+1,0)

            length = l + r + 1
            dic[num] = length
            dic[num-l] = length
            dic[num+r] = length
            best = max(best,length)
        
        return best