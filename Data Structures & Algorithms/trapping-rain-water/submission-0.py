class Solution:
    def trap(self, height: List[int]) -> int:
        left_most = []
        right_most = []
        start = 0
        main_ans = 0
        for i in height : 
            if i >= start :
                start = i 
            left_most = left_most + [start]
        start = 0
        for i in range(len(height)) :
            index = len(height) - i - 1
            num = height[index]
            if num >= start :
                start = num 
            right_most = right_most + [start]
        right_most = right_most[::-1]
        for i in range(len(height)):
            left_max = left_most[i]
            right_max = right_most[i]
            min = 0
            if left_max < right_max :
                min = left_max
            else :
                min = right_max
            ans = min - height[i]
            main_ans = main_ans + ans



       
        return main_ans
        