class Solution:
    def findMin(self, nums: List[int]) -> int:
        r = len(nums) - 1
        l = 0

        while l < r:
            if nums[r] > nums[l]:
                r -= 1
            if nums[l] > nums[r]:
                l += 1
        return min(nums[l], nums[r])