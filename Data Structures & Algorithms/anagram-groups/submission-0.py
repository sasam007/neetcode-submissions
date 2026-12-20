class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict = defaultdict(list)
        for str in strs:
            frq = frozenset(Counter(str).items())
            dict[frq].append(str)
        return list(dict.values())