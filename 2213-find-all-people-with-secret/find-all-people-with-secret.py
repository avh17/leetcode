class Solution:
    def findAllPeople(self, n: int, meetings: list[list[int]], firstPerson: int) -> list[int]:
        meetings.sort(key=lambda x: x[2])

        meetings_dict = defaultdict(list)

        for person1, person2, time in meetings:
            meetings_dict[time].append([person1, person2])

        has_secret = {0, firstPerson}

        for time, meeting in meetings_dict.items():
            graph = defaultdict(list)
            seen = set()

            for person1, person2 in meeting:
                graph[person1].append(person2)
                graph[person2].append(person1)

                if person1 in has_secret:
                    seen.add(person1)

                if person2 in has_secret:
                    seen.add(person2)

            queue = deque(seen)

            while queue:
                person = queue.popleft()

                for nei in graph[person]:
                    if nei not in has_secret:
                        has_secret.add(nei)
                        queue.append(nei)

        
        return list(has_secret)