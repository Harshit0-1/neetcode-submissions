class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area  = 0
        all_ans = []
        first_pointer = 0
        second_pointer = len(heights)-1
        num1 = heights[first_pointer]
        num2 = heights[second_pointer]
        l = min(num1 , num2)
        print(l)
        b = second_pointer - first_pointer
        print(b)
        while first_pointer < second_pointer :
            num1 = heights[first_pointer]
            num2 = heights[second_pointer]
            l = min(num1 , num2)
            b = second_pointer - first_pointer
            all_ans.append(l*b)
            if num1 < num2 :
                first_pointer +=1
                

            else :
                second_pointer -= 1
        main = all_ans.sort()
        print(main)
        return all_ans[-1]


        

        


                


    
        