class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s = s.strip()
        wordArray = s.split(" ")
        return len(wordArray[-1])