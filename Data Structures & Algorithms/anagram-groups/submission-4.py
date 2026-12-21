class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hasmap = {}
        for i in strs :
            count = [0] * 26
            for j in i :
                index = ord(j) - ord('a')
                count[index] = count[index] + 1
            if tuple(count) in hasmap.keys() :  
                hasmap[tuple(count)].append(i)
            if tuple(count) not in hasmap :
                
                hasmap[tuple(count)] = [i]

        
        
        return list(hasmap.values())
            


                    