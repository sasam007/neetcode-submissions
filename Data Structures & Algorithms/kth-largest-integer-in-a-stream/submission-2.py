from bisect import bisect_left
class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.elems = sorted(nums)
        if len(nums) == 0:
            self.kth = None
        else:
            self.kth = self.elems[-k + 1]
        self.k = k
    def add(self, val: int) -> int:
        i = bisect_left(self.elems, val)
        self.elems.insert(i, val)
        if self.kth is not None and val > self.kth: 
            self.kth = val
        return self.elems[-self.k]