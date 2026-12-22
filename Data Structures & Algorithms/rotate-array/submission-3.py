class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k = k % n
        # nums[:] = nums[n-k:] + nums[:n-k]

        def swap(i,j):
            while i < j:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
                j -= 1
        
        swap(0,n-1)
        swap(0,k-1)
        swap(k,n-1)