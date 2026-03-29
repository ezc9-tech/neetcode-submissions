class Solution:
    def longestConsecutive(self, nums):
        if not nums:
            return 0

        onlyUniqueNumsArray = sorted(set(nums))

        longestConsecutiveCount = 1
        currentCount = 1

        for index in range(1, len(onlyUniqueNumsArray)):
            if onlyUniqueNumsArray[index] == onlyUniqueNumsArray[index - 1] + 1:
                currentCount += 1
                longestConsecutiveCount = max(longestConsecutiveCount, currentCount)
            else:
                currentCount = 1

        return longestConsecutiveCount
