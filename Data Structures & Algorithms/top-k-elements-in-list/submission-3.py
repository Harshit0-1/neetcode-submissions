from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # hashmap = {}
        # freq = [[] for i in range(len(nums) + 1)]
        # for i in nums :
        #     if i not in hashmap :
        #         hashmap[i] = [nums.count(i)] 
        # count = Counter(nums)
        # print(count)
        hashmap = {}
        for num in nums:
            if num in hashmap:
                hashmap[num] += 1
            else:
                hashmap[num] = 1

       
        
        sortedH = sorted(hashmap.items() ,key = lambda item : item[1] ,reverse =True)
        print(sortedH) 

        ans = []
        for i in range(k):
            ans = ans + [sortedH[i][0]]
        print(ans)
        return sorted(ans)


      
        
            

        