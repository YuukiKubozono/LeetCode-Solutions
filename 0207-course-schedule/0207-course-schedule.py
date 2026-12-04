class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph = {}

        for a, b in prerequisites:
            if a not in graph:
                graph[a] = []
            graph[a].append(b)
        
        path = set()
        done = set()

        def dfs(course):
            if course in path:
                return False
            if course in done:
                return True
            if course not in graph:
                done.add(course)
                return True
            path.add(course)
            for need in graph[course]:
                if not dfs(need):
                    return False
            path.remove(course)
            done.add(course)
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return False
        return True