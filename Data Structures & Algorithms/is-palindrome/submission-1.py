class Solution:
    def isPalindrome(self, s: str) -> bool:
        s.strip()
        newString = ""
        for char in s:
            if char.isalnum():
                newString += char.lower()
        print(newString)
        return newString == newString[::-1]