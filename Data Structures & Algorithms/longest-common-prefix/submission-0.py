class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        for index in range(len(strs[0])):
            for string in strs:
                if index == len(string) or string[index] != strs[0][index]:
                    return string[:index]
        return strs[0]