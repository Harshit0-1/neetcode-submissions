class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        main = [0] * len(temperatures)
        for i in range(len(temperatures)) :
            temp = temperatures[i]
            if len(stack) > 0 :
                while temp > stack[-1][0]  : 
                    diff = i - stack[-1][1] 
                    main[stack[-1][1] ] = diff
                    stack.pop()
                    if len(stack) == 0 :
                        break

            
            stack.append((temp , i))
        return main
