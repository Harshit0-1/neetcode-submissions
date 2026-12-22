class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hasmap = {}
        for i in nums :
            if i not in hasmap : 
                hasmap[i] = 1
            else :
                hasmap[i] = hasmap[i] +  1 
        sorted_keys = sorted(hasmap , key = hasmap.get , reverse=True) 
        return sorted_keys[:k]
        