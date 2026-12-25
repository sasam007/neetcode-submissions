class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        best = 0
        j = 0
        for n in nums.copy():
            tot = 0
            i = 0
            if n -1 not in nums:
                while n + i in nums:
                    tot +=1
                    nums.remove(n+i)
                    i+=1
            best = max(best, tot)
        return best
                