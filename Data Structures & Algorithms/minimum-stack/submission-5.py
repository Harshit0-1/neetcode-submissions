class MinStack:

    def __init__(self):
        
        self.arr = []
        self.min_value =  float('inf')
        self.min_arr = []
        

    def push(self, val: int) -> None:
        
        self.min_arr.append(val)
        self.min_arr.sort()

        self.arr.append(val)
        return None 

        

    def pop(self) -> None:
        pop_value = self.arr.pop()
        self.min_arr.remove(pop_value)
        return None 

    def top(self) -> int:
        print(self.arr)
        return self.arr[-1]
        

    def getMin(self) -> int:
        return self.min_arr[0]
    

