class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        def dfs(openCnt, closeCnt, s):
            if openCnt == closeCnt == n:
                res.append(s)
                return
            if openCnt < n:            # can still open
                dfs(openCnt + 1, closeCnt, s + '(')
            if closeCnt < openCnt:     # can close without going invalid
                dfs(openCnt, closeCnt + 1, s + ')')
        dfs(0, 0, "")
        return res
