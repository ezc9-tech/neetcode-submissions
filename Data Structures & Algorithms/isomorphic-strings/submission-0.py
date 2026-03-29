class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        hashmap1, hashmap2 = {}, {}

        for index in range(len(s)):
            c1, c2 = s[index], t[index]
            if (c1 in hashmap1 and hashmap1[c1] != c2) or (c2 in hashmap2 and hashmap2[c2] != c1):
                return False
            hashmap1[c1] = c2
            hashmap2[c2] = c1
        return True
            

