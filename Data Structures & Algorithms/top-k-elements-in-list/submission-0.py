class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        dict={}
        lst=[]
        
        for i in nums:
            if i in dict:
                dict[i]+=1
            else:
                dict[i]=1
        
        while len(lst)!=k:
            most_freq=max(dict, key=dict.get)
            dict.pop(most_freq)
            lst.append(most_freq)
            
        return lst    