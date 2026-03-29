class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        HashSet = {}
        for num in nums:
            if num not in HashSet:
                HashSet[num] = 1
            else: return True
        return False