class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        main = set()
        for i in nums :
            if i  not in main :
                main.add(i)
            else :
                return True

        return False