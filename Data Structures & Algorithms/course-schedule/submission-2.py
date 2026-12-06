class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        adjacency = defaultdict(list)
        indegree = [0]*numCourses
        queue = []
        finish = 0

        for i,j in prerequisites:
            adjacency[i].append(j)
            indegree[j]+=1

        for i in range(len(indegree)):

            if indegree[i]==0:

                queue.append(i)

        while queue:

            node = queue.pop(0)
            finish+=1

            for nei in adjacency[node]:

                indegree[nei]-=1
                if indegree[nei]==0:

                    queue.append(nei)

        return finish==numCourses



        

        