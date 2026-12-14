class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashmap1 = {}
        hashmap2 = {}
        for i  in  s :
            if i not in hashmap1 :
                hashmap1[i] = 1 
            else :
        
                hashmap1[i] = hashmap1[i] + 1
        for j in t :
            if j not in hashmap2 :
                hashmap2[j] = 1 
            else :
                hashmap2[j] = hashmap2[j] + 1
        print(hashmap1)
        print(hashmap2)
        if hashmap1 == hashmap2 :
            return True 
        return False

        
        