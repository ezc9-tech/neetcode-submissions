class Solution:
    def isMajorityElement(self, nums: List[int], target: int) -> bool:
        hashmap = {}

        if target not in nums:
            return False

        for num in nums:
            if num not in hashmap:
                hashmap[num] = 1
            else:
                hashmap[num] += 1
        
        if hashmap[target] > (len(nums) / 2):
            return True
        return False