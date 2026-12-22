class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """

        i, j = m-1, n-1
        write = n+m-1
        while i >= 0 and j >= 0:
            if nums1[i] < nums2[j]:
                nums1[write] = nums2[j]
                j -= 1
            else:
                nums1[write] = nums1[i]
                i -= 1
            write -= 1
        
        # if i < 0:
        #     nums1[:write+1] = nums2[:j+1]

        while j >= 0:
            nums1[write] = nums2[j]
            j -= 1
            write -= 1





