class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hasmap = set()
        for i in nums :
            if i not in hasmap :
                hasmap.add(i)
            else :
                return True
        return False
