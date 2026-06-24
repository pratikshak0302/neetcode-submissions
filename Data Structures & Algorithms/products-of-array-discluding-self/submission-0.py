class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        i=0
        lst=[]

        while i<len(nums):
            prod=1
            for j in range(len(nums)):
                if j==i:
                    continue
                else:
                    prod*=nums[j]
            lst.append(prod)
            i+=1

        return lst
      