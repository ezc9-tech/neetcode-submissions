class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashset = set(nums)
        return not bool(len(hashset) == len(nums))
