class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        graph = defaultdict(list)

        for dst, src in prerequisites:
            graph[src].append(dst)

        UNVISITED = 0
        VISITING = 1
        VISITED = 2

        states = [UNVISITED]*numCourses
        res = []

        def dfs(node):
            state = states[node]
            if states[node] == VISITED:
                return True
            if states[node] == VISITING:
                return False

            states[node] = VISITING
            for nei in graph[node]:
                if not dfs(nei):
                    return False

            states[node] = VISITED
            res.append(node)
            return True

        for node in range(numCourses):
            if not dfs(node):
                return []

        return res[::-1]

