class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indexes = []
        hashmap = {}
        for index in range(len(nums)):
            if target - nums[index] in hashmap:
                indexes.append(hashmap[target-nums[index]])
                indexes.append(index)
                return indexes
            if nums[index] not in hashmap:
                hashmap[nums[index]] = index