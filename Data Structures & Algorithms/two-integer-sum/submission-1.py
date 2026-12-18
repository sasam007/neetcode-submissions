class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for _,n in enumerate(nums):
            if target - n in seen:
                return [seen[target-n], _]
            seen[n] =  _
