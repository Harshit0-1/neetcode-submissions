class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0 
        right = len(numbers) - 1
        ans = []
        while left < right :
            num1 = numbers[left]
            num2 = numbers[right]
            if (num1 + num2) > target :
                right = right - 1 
            elif (num1 + num2) < target : 
                left = left + 1
            else :
                ans = ans + [[left+1 , right+1]]
                left = left + 1
        print(ans)
        return ans[-1]

        