class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        map = {
            "row" : {},
            "column" : {},
            "block" :{}
        }
        lena = len(board)
        for i in range(lena) : 
            for j  in range(lena) :
                number = board[i][j]
                
                if number == "." :
                    continue 
                
                if i not in map['row'] :
                    map['row'].setdefault(i , set())
                if number in map['row'][i] :
                    return False
                map['row'][i].add(number)
               
                if j not in map['column'] :
                    map['column'].setdefault(j, set())

                if number in map['column'][j] :
                    print(map)

                    return False
                map['column'][j].add(number)
                blocki = i//3
                blockj = j//3
                block_tuple = (blocki , blockj)
                
                if block_tuple not in map['block'] :
                    map['block'].setdefault(block_tuple , set())
                if number in map['block'][block_tuple] :
                    print(map)
                    return False 
                map['block'][block_tuple].add(number)
        return True
                

                
                
                
              


        