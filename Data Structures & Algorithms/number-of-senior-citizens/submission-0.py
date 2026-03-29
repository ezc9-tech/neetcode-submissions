class Solution:
    def countSeniors(self, details: List[str]) -> int:
        res = 0

        for senior in details:
            age = int(senior[11:13])
            if age > 60:
                res += 1
        return res