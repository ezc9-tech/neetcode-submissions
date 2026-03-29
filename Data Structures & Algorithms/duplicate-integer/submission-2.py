class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        emptyHashMap = []

        for num in nums:
            if num not in emptyHashMap:
                emptyHashMap.append(num)
            else:
                return True
        return False