class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        lens = len(nums) 
        nums.sort()
        print(nums)
        main_ans = []
        if(lens > 2) :
            for i in range(lens-2) :
                
                j = i + 1 
                k = lens - 1 
                while j < k  :
                    sum =  nums[i] + nums[j] + nums[k] 
                    if sum == 0 :
                        print(nums[i] , nums[j] , nums[k])
                        ans = [nums[i] , nums[j] , nums[k]]
                        print(ans)
                        if ans not in main_ans :
                            main_ans = main_ans + [ans]
                        j = j + 1 
                    elif sum > 0 : 
                        k = k - 1
                    elif 0 > sum  :
                         j = j+ 1
            return main_ans
        else :
            return []

        
                




       





        
        
                

        
        