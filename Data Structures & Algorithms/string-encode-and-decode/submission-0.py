class Solution:

    def encode(self, strs: List[str]) -> str:
        answer = ""
        for string in strs:
            answer += str(len(string)) + "#" + string
        return answer

    def decode(self, s: str) -> List[str]:
        decoded = []
        index = 0

        while index < len(s):
            j = index
            while s[j] != "#":
                j += 1
            length = int(s[index:j])
            index = j + 1
            j = index + length
            decoded.append(s[index:j])
            index = j
        return decoded