class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        a = 0
        best = 0
        counts = {}        
        for b,c in enumerate(s):
            counts[c] = counts.get(c, 0) + 1
            while (b - a + 1) - max(counts.values()) > k:
                counts[s[a]] -= 1
                a += 1

            best = max(best, b - a + 1)
        return best