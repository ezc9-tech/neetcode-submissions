class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashset = {}
        for i in range(0, len(nums)):
            result = target - nums[i]
            if result in hashset:
                return [hashset[result], i]
            if nums[i] not in hashset:
                hashset[nums[i]] = i
             

