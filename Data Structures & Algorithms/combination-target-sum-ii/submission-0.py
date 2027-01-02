class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        self.current = []
        self.result = []
        self.add(0, target, sorted(candidates))
        return self.result
        
    def add(self, i, target, candidates):
        if target == 0:
            self.result.append(self.current.copy())
            return
        elif target < 0 or i >= len(candidates):
            return
        
            
        self.current.append(candidates[i])
        self.add(i+1, target - candidates[i], candidates)

        self.current.pop()
        while i < len(candidates) -1 and candidates[i+1] == candidates[i]:
            i+=1
        self.add(i+1, target, candidates)
        return