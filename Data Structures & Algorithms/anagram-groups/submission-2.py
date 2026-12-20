class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        main_ans = []
        hasmap = {}
        for i in strs :
            word = "".join(sorted(i))
            if word not in hasmap :
               hasmap[word] = [i]
            else :
                current_arr = hasmap[word]
                current_arr.append(i) 
        
        main_ans = []
        for i in hasmap.values() :
            main_ans.append(i)
        return main_ans
        

                    