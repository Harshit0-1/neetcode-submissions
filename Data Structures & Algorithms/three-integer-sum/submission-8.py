class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
 
    
        
        k = len(nums) - 1 
        nums.sort()
        ans = []
        for i in range(len(nums)) :
            j = i + 1



            while j < k :
                sum = nums[i] + nums[j] + nums[k] 
                print(nums[i] , nums[j] , nums[k] , sum )
                if sum < 0:
                    
                        

                    
                   
                    j  = j + 1 
                elif sum == 0 :
                    if [nums[i],nums[j],nums[k]] not in ans :
                            ans.append([nums[i],nums[j],nums[k]])
                    j = j + 1 

                else :
                    k = k - 1
           
            k = len(nums) - 1 

        return ans
            
            
            

            

        

            
        
        