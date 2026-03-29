class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        elementOccurenses = {}
        answer = []

        for index in range(len(nums)):
            if nums[index] not in elementOccurenses:
                elementOccurenses[nums[index]] = 1
            else:
                elementOccurenses[nums[index]] += 1

        sortedKeys = sorted(
            elementOccurenses,
            key=elementOccurenses.get,
            reverse=True
        )

        return sortedKeys[:k]
