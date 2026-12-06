class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hm = {}

        for i in nums:
            if i in hm:
                hm[i] += 1
            else:
                hm[i] = 1
        
        vals = sorted(hm, key = lambda x: hm[x], reverse = True)
        return vals[:k]