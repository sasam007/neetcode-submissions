class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        i = 0
        j = len(nums) - 1
        valid = []
        for _,n in enumerate(nums):
            if _ > 0 and nums[_] == nums[_-1]:
                continue
            i = _ + 1
            j = len(nums) - 1
            while i < j:
                if n + nums[i] + nums[j] < 0:
                    i +=1
                elif n + nums[i] + nums[j] > 0:
                    j-=1 
                else:
                    valid.append([n,nums[i], nums[j]])
                    while i< j and nums[j-1] == nums[j]:
                        j-=1
                    while i< j and nums[i+1] == nums[i]:
                        i+=1
                    j-=1
                    i+=1
        return valid