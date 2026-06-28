class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i in range(len(nums)):
            current = nums[i]
            if (target - current) in hashmap:
                return([hashmap[target - current], i])
            else:
                hashmap[current] = i
        r