class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        for i in nums :
            if i not in hashmap :
                hashmap[i] = [nums.count(i)] 
            # else:
            #     value = hashmap[i]
            #     value = value + [i]
            #     hashmap[i] = value 4
        print(hashmap)
        sortedH = sorted(hashmap.items() ,key = lambda item : item[1] ,reverse =True)
        print(sortedH) 

        ans = []
        for i in range(k):
            ans = ans + [sortedH[i][0]]
        print(ans)
        return sorted(ans)


        # for i in hashmap :
        #     ans = ans + [hashmap[i]]
        # rlist = sorted(ans, reverse=True)
        # main = rlist[:k]
        
            

        