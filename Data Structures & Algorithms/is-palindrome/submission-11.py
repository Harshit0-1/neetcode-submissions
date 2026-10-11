class Solution:
    def isPalindrome(self, s: str) -> bool:
       
        
       
            filtered_str = ""
            for i in s :
                if 48<= ord(i) <=57 or (65 <= ord(i) <= 90 or 97<= ord(i) <= 122):
                    i = i.lower()
                    filtered_str += i 
                
            
            lens = len(filtered_str)
            left = 0 
            right = lens - 1 
            count = 0
            
            if(filtered_str != " ") : 
                while left < right :
                    if filtered_str[left] != filtered_str[right] :
                        return False
                    else : 
                        print("this are matched pair : " , filtered_str[left])
                        left += 1 
                        right -= 1 
                return True
            else :
                return True
       
              




        
        