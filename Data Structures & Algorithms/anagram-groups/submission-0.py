class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        lena = len(strs)
       
        hashmap = {}
        for i in strs:
            
            sortedi = "".join(sorted(i))
            
            if sortedi not in hashmap :
                hashmap[sortedi] = [i] 
            else :
                group = hashmap[sortedi]
                print(group)
                group = group + [i]
                hashmap[sortedi] = group
        print(hashmap)
        ans= []
        for i in hashmap :
            sub = hashmap[i]
            ans = ans + [sub]
           
        return ans
            

                
        
            
                
            

        
    

       
        