class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = Counter(nums)
        bucket = [[] for _ in range(len(nums) + 1)]
        for num, f in freq.items():
            bucket[f].append(num)

        result = []
        for i in range(len(nums), 0, -1):
            for num in bucket[i]:
                result.append(num)
                if len(result) ==k:
                    return result

        
        
