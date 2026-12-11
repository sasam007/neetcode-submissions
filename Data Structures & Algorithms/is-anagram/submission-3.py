class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        compte = {}
        for c in t:
            compte[c] = compte.get(c,0) + 1

        for c in s:
            if compte.get(c,0) == 0:
                return False
            else :
                compte[c] -= 1
                
        return True