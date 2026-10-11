class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        print(nums)
        pairs = []
        sub = []
        ans = []
        if len(nums) !=0 :
            for i in range(len(nums)) :
                if i == 0 or len(sub) == 0:
                    sub = sub + [nums[i]]
                    if len(nums) == 1 :
                        return 1


                
                else :
                    if sub[-1] + 1 == nums[i] or nums[i] in sub  :
                        
                        
                    
                        if nums[i] not in sub :   
                            sub = sub + [nums[i]]
                        
                        if i == len(nums)-1: 
                            pairs = pairs + [sub]
                            ans = ans + [len(sub)]
                    else :
                        pairs = pairs + [sub]
                        ans = ans + [len(sub)]
                    
                        sub = []
                        sub = sub  + [nums[i]]

            print("pairs are " , pairs)
            print(ans)
            ans.sort()
            return ans[-1]
        else :
            return 0


        

       
