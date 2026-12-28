class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hashset = {}

        for num in nums:
            if num in hashset:
                hashset[num] += 1
            else:
                hashset[num] = 1
        
        return max(hashset, key=hashset.get)