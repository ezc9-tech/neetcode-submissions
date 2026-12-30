class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        most = {}

        for number in nums:
            if number not in most:
                most[number] = 1
            else:
                most[number] += 1
        
        result = sorted(most.items(), key = lambda item: item[1], reverse=True)
        return [item[0] for item in result[:k]]