class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        seen = {s[0] : 0}
        i = 0
        j = 0
        best = 1
        while j < len(s) - 1:
            if s[j+1] in seen:
                best = max(best, j + 1-i)
                prev_i = i
                i = seen[s[j+1]] + 1
                for k in range(prev_i, i):
                    seen.pop(s[k])
                seen[s[j+1]] = j+1
            j+=1
            seen[s[j]] = j

        best = max(best, j + 1 -i)
        return best