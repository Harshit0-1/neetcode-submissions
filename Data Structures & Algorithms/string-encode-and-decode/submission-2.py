class Solution:

    def encode(self, strs: List[str]) -> str:
        string = ""
        for i in strs :
           
                string = string + i + "# "
        return string
        



    def decode(self, s: str) -> List[str]:
        print(s)
        s= s.split("# ")
        lens = len(s)
        return s[0: lens-1]
