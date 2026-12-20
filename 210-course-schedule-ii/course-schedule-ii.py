class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        # 0 (src) -> 1 (dst) (src) -> 3
        #         -> 2 -> 3
        # 0->1 1->0
        graph = defaultdict(list)
        indegree = [0]*numCourses

        for dst, src in prerequisites:
            graph[src].append(dst)
            indegree[dst] += 1

        q = deque()
        
        for node in range(numCourses):
            if indegree[node]==0:
                q.append(node)

        courses_finished = 0
        res = []
        while q:
            cur_node = q.popleft()
            courses_finished+=1
            res.append(cur_node)
            for nei in graph[cur_node]:
                indegree[nei]-=1
                if indegree[nei]==0:
                    q.append(nei)

        return res if courses_finished==numCourses else []
        