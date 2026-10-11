class Solution:
    def isPalindrome(self, s: str) -> bool:
        lens = len(s)
        left  = 0 
        right = lens-1 
        s = s.lower()
        print(s)
        main_string = []
        for i in s :
            if (65 <= ord(i) and ord(i) <=90 ) or (97 <= ord(i) and ord(i) <= 122) or (48 <= ord(i) and 57 >= ord(i)) :
                
                main_string.append(i)
        print(main_string)
        right = len(main_string) -1


        while left < right :
            print(main_string[left])
            print(main_string[right])
            if main_string[left] == main_string[right] :
                
                print(s[left])
                left += 1 
                right -= 1

            else :
                return False
        return True

        