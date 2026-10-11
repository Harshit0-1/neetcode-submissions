class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        main = []
        for i in nums :
            if i  not in main :
                main = main + [i]
            else :
                return True

        return False