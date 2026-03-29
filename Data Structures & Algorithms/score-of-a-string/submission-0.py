class Solution:
    def scoreOfString(self, s: str) -> int:
        total = 0
        l = 0
        for c in s[1::]:
            total += abs(ord(c) - ord(s[l]))
            l += 1
            
        return total