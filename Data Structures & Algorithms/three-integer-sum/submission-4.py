class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = []
        for i in range(n-2):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            p1, p2 = i+1, n-1
            while p1 < p2:
                if nums[i] + nums[p1] + nums[p2] == 0:
                    res.append([nums[i],nums[p1],nums[p2]])
                    p1 += 1
                    p2 -= 1
                    while p1 < p2 and nums[p1] == nums[p1-1]:
                        p1 += 1
                    while p1 < p2 and nums[p2] == nums[p2+1]:
                        p2 -= 1
                elif nums[i] + nums[p1] + nums[p2] > 0:
                    p2 -= 1
                else:
                    p1 += 1
                
        
        return res
