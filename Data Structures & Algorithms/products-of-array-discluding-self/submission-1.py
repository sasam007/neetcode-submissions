class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        zeros = set()
        for i,n in enumerate(nums): 
            if n !=0:
                prod *=n
            else:
                zeros.add(i)
        if len(zeros) > 1:
            return [0 for n in nums]

        output = []
        for i, n in enumerate(nums):
            if n == 0:
                output.append(prod)
            elif len(zeros) == 1:
                output.append(0)
            else:
                output.append(int(prod / n))
        return output