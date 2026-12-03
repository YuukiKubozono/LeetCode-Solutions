class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        graph = {}

        for i in range(len(equations)):
            pre = equations[i][0]
            suf = equations[i][1]
            val = values[i]
            if pre not in graph:
                graph[pre] = []
            if suf not in graph:
                graph[suf] = []
            graph[pre].append((suf, val))
            graph[suf].append((pre, 1 / val))

        def dfs(cur, target, product, seen):
            if cur == target:
                return product
            seen.add(cur)
            for nxt, weight in graph[cur]:
                if nxt in seen:
                    continue
                result = dfs(nxt, target, product * weight, seen)
                if result != -1.0:
                    return result
            return -1.0

        ans = []
        
        for i in range(len(queries)):
            q_pre = queries[i][0]
            q_suf = queries[i][1]
            if q_pre not in graph or q_suf not in graph:
                ans.append(-1.0)                
            else:
                seen = set()
                ans.append(dfs(q_pre, q_suf, 1.0, seen))
        return ans