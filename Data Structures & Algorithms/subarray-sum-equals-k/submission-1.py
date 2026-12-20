class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        dic = {0:1}
        prefix = 0
        total = 0
        for num in nums:
            prefix += num
            if prefix - k in dic:
                total += dic[prefix-k]
            dic[prefix] = dic.get(prefix,0) + 1
        
        return total
