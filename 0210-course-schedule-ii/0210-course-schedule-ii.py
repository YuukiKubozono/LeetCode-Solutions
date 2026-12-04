class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        graph = {}
        for i in range(len(prerequisites)):
            if prerequisites[i][0] not in graph:
                graph[prerequisites[i][0]] = []
            graph[prerequisites[i][0]].append(prerequisites[i][1])
        
        path = set()
        done = set()
        ans = []
        def dfs(course):
            if course in path:
                return False
            if course in done:
                return True
            if course not in graph:
                done.add(course)
                ans.append(course)
                return True
            path.add(course)
            for need in graph[course]:
                if not dfs(need):
                    return False
            path.remove(course)
            done.add(course)
            ans.append(course)
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return []
        return ans
        
        