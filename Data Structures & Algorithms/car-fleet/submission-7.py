class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        cars = list(zip(position , speed))
        cars = sorted(cars , reverse=True)
        for position , speed in cars : 
            print(position , speed)
            currentPosition = position
            leftDistance = target - currentPosition
            time = leftDistance/speed
            if len(stack) == 0 :
                stack.append(time)
            elif time not in stack :
                if time > stack[-1] :
                    stack.append(time)
        return len(stack)



