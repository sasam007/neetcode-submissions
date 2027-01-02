import math
import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for i, p in enumerate(points):
            heap.append((math.sqrt(p[0]**2 + p[1]**2), i))
        heapq.heapify(heap)
        result = []
        while k > 0 and heap: 
            _ , i = heapq.heappop(heap)
            result.append(points[i])
            k-=1
        return result

