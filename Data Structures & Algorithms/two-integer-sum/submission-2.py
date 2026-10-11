class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap = {}
        for i in range(0 , len(nums)) :
            
            sub = target - nums[i]
            if nums[i] not in hashMap :
                hashMap[nums[i]] = i 
            print("sub : {0}".format(sub))
            if sub in hashMap :
                print(hashMap[sub])
                print(i)
                if hashMap[sub] != i :
                    return [hashMap[sub] , i]
        print(hashMap)
            
            

            
        