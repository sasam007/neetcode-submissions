class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0 for _ in range(len(temperatures))]
        stack = []
        for i,temp in enumerate(temperatures):
            while len(stack) > 0 and temp > temperatures[stack[-1]]:
                j = stack.pop()
                result[j] = i -j
            stack.append(i)
    
        return result

