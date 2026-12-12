class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        ans = []
        path = []
        open = 0
        close = 0

        def dfs():
            nonlocal open
            nonlocal close
            if open == n and close == n:
                ans.append("".join(path))
                return
            if open < n:
                path.append("(")
                open += 1
                dfs()
                path.pop()
                open -= 1
            
            if close < open:
                path.append(")")
                close += 1
                dfs()
                path.pop()
                close -= 1
        dfs()
        return ans
        