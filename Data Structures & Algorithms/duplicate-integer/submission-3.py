class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hasmap = []
        for i in nums :
            if i not in hasmap :
                hasmap.append(i)
            else :
                return True
        return False
