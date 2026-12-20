class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded +=  str(len(s)) + "#"+ s
        return encoded
            
    def decode(self, s: str) -> List[str]:
        decoded = list()
        i = 0
        while i < len(s):
            j=i
            num = 0
            
            while s[j] != '#':
                num = num*10 + int(s[j]) 
                j+=1
            decoded.append(s[j+1: j+1+num])
            i= j + 1 + num
        return decoded