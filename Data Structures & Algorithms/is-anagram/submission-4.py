class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        lena = len(s)
        lenb = len(t)
        if lena == lenb :
            s = list(s)
            s.sort()
            t = list(t)
            t.sort()
            if s == t :
                return True 
            else :
                return False
        
        else :
            return False