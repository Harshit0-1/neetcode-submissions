class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        mul = 1
        zero_position = []
        index = 0
        for i in nums : 
            mul = mul *  i

            if i == 0 :
                zero_position = zero_position + [index]
            index = index + 1 
        print(zero_position)
        if len(zero_position) == 0 :
            print("mai non zero kai andar hu " )
            ans = []
            for i in nums : 
                real_sum = mul/i 
                ans = ans + [int(real_sum)]
            return ans
        else :
            if len(zero_position) < 2 : 
                print("mai  zero kai andar hu " )
                mul = 1
                for i in range(len(nums)) :
                    if i not in  zero_position :
                        print("the i are " , i)
                        mul = mul * nums[i]
                    
                    
                print("the multiply is " , mul)


                ans = []
                for i in range(len(nums)) :
                    if nums[i] != 0 :
                        ans = ans + [0]
                    else : 
                        ans = ans + [mul]
                return ans 
            else:
                ans = []
                for i in nums :
                    ans = ans + [0]
                return ans 
                    





        
       
        

        



        # for i in nums :
        #     ans = ans * i 
        # print(ans)
        # if ans !== 0 :
        #     for i in nums 
            