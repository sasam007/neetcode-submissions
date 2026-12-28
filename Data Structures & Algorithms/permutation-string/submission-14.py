class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        i = 0 
        j = 0
        to_see = {}
        for c in s1:
            to_see[c] = to_see.get(c, 0) + 1

        while j < len(s1):
            if s2[j] in to_see:
                to_see[s2[j]] -=1
            j+=1
        while j < len(s2):
            if all(v == 0 for v in to_see.values()):
                return True
            if s2[j] in to_see:
                to_see[s2[j]] -= 1
            if s2[i] in to_see:
                to_see[s2[i]] += 1
            i+=1
            j+=1
        if all(v == 0 for v in to_see.values()):
                return True
        return False  
            
            
            
