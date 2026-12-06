class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hm = {}
        for s in strs:
            a = "".join(sorted(s))
            if a in hm:
                hm[a].append(s)
            else:
                hm[a] = [s]

        return list(hm.values())