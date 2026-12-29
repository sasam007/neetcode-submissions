import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = [-x for x in nums]
        heapq.heapify(heap)
        while len(heap)> len(nums) - k + 1:
            heapq.heappop(heap)
        return -heap[0]