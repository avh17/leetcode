class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph = defaultdict(list)
        indegree = [0]*numCourses

        for nextCourse, course in prerequisites:
            graph[course].append(nextCourse)
            indegree[nextCourse]+=1

        q = deque()
        for i in range(numCourses):
            if indegree[i]==0:
                q.append(i)

        courses_finished = 0
        while q:
            cur_node = q.popleft()
            courses_finished += 1
            for nei in graph[cur_node]:
                indegree[nei]-=1
                if indegree[nei]==0:
                    q.append(nei)

        return courses_finished==numCourses
