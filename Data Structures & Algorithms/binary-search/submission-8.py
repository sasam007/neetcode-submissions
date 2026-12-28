class Solution:
    def search(self, nums: List[int], target: int) -> int:
        i = 0
        j = len(nums)
        while i < j:
            c =(j+i) // 2
            if nums[c] > target:
                j = c
            elif nums[c] < target:
                i = c + 1
            else:
                return c
        return -1
