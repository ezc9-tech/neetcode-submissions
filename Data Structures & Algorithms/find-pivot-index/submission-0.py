class Solution:
    def pivotIndex(self, nums):
        total = sum(nums)
        prefixTotal = 0

        for index in range(len(nums)):
            rightTotal = total - prefixTotal - nums[index]

            if rightTotal == prefixTotal:
                return index
            
            prefixTotal += nums[index]
        return -1