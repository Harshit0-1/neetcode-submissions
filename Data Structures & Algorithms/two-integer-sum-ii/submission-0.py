class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        lena = len(numbers)
        left = 0 
        right = lena - 1 
        while left < right :
            sum = numbers[left] + numbers[right]
            if numbers[left] + numbers[right] == target :
                return [left + 1 , right + 1]
            else :
                if sum > target :
                    right -= 1 
                else :
                    left += 1
        