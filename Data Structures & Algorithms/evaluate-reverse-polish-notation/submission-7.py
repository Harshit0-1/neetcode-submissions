class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        main_array = []
        symbol_list = ['+' , '-' , '/' , '*' , '%' , '^']
        ans = 0 
        for i in tokens : 
            if i not in symbol_list :
                main_array.append(int(i))
            else :
                print("this is the main array : " , main_array)
                if i == "+" :
                    ans = main_array[-2] + main_array[-1]
                elif i == "-" :
                    ans = main_array[-2] - main_array[-1]
                elif i == "*" :
                    ans = main_array[-2] * main_array[-1]
                elif i == "/" :
                    ans = main_array[-2] / main_array[-1] 
                    ans = int(ans)
                elif i == "%" :
                    ans = main_array[-2] % main_array[-1]
                elif i == "^" :
                    ans = main_array[-2] ^ main_array[-1] 
                main_array.pop()
                main_array.pop()

                main_array.append(ans) 
        return main_array[0]