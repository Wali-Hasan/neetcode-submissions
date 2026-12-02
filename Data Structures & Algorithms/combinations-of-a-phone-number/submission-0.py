class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if len(digits) == 0:
            return []
        rep = {
            '2': ['a', 'b', 'c'],
            '3': ['d', 'e', 'f'],
            '4': ['g', 'h', 'i'],
            '5': ['j','k','l'],
            '6': ['m', 'n', 'o'],
            '7': ['p','q', 'r', 's'],
            '8': ['t', 'u', 'v'],
            '9': ['w', 'x', 'y', 'z']
        }

        res = []

        def dfs(i, s = ""):
            if i == len(digits):
                res.append(s)
                return
            for c in rep[digits[i]]:
                dfs(i+1, s + c)
        dfs(0)
        return res

        