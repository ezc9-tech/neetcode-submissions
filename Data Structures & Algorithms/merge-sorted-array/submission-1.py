class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        l = 0
        length = m + n
        for num in nums2:
            while nums1[l] != 0:
                l += 1
            nums1[l] = num
            l = 0
        nums1.sort()