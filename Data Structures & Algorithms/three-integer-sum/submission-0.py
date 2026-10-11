class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        lens = len(nums) 
        right = lens - 1 
        main_ans = []
        nums.sort()
        print(nums)
        for i in range(lens) :
            if i < lens - 1 :
                left = i + 1 
                
               
            while left < right :
                
                sum = nums[left] + nums[i] + nums[right]
                print("{} + {} + {} : {}".format(nums[i] , nums[left] , nums[right] , sum))
                if sum == 0 :
                    ans = [nums[i] , nums[left] , nums[right]]
                    if ans not in main_ans : 
                        main_ans.append(ans)
                    left += 1 
                    right -= 1 
                else :
                    if sum < 0 :
                        left += 1 
                    else :
                        right -= 1 
            right = lens - 1
           
        return main_ans





        
        
                

        
        