from bisect import bisect_left
class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.elems = sorted(nums)[-k:]
        self.k = k
    def add(self, val: int) -> int:
        if len(self.elems) < self.k or val > self.elems[0]:
            i = bisect_left(self.elems, val)
            self.elems.insert(i, val)
            if len(self.elems) > self.k:
                self.elems.pop(0)            
        return self.elems[0]