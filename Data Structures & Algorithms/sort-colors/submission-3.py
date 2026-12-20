class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        count = [0] * 3
        for num in nums:
            count[num] += 1

        p = 0
        for i in range(3):
            c = count[i]
            delta = 0
            while p < n and delta < c:
                nums[p] = i
                p += 1
                delta += 1

            
            
    
        



            
         
