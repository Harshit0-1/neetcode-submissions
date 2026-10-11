class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        openBracket = ['[', '{' , '(']

        for i in range(len(s)) :
            bracket = s[i]
            if bracket in openBracket: 
                stack = stack + [bracket]
            else :
                if len(stack) > 0 : 
                    print(stack)
                    if stack[-1] == "[" and bracket == ']' :
                        stack.pop()
                    elif stack[-1] == "{" and bracket == '}' :
                        stack.pop()
                    elif stack[-1] == "(" and bracket == ')' :
                        stack.pop()
                    else :
                    
                        return False
                else :
                    return False
                    
        print(stack)
        if len(stack) == 0 :
            return True
        else :
            return False
            
            
            
            

        