class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        unique = sorted(set(nums))

        consecutive = 1
        current = 1

        for index in range(1, len(unique)):
            if unique[index] != (unique[index - 1] + 1):
                consecutive = max(current, consecutive)
                current = 0
            
            current += 1

        return max(current, consecutive)