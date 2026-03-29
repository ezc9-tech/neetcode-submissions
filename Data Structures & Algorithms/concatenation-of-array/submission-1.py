class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        newArray = [] + nums + nums
        return newArray