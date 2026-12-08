class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
    
        dist = 0
        max_heap = []
        res = []

        for point in points:
            p = point[0]
            q = point[1]

            dist = -(math.sqrt((p)*(p) + (q)*(q)))
            heapq.heappush(max_heap,(dist,(p,q)))

            if len(max_heap)>k:
                heapq.heappop(max_heap)

        for _ in range(k):

            res.append(heapq.heappop(max_heap)[1])

        return res

