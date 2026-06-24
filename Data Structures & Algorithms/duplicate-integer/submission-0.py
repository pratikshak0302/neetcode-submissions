class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        size=len(nums)
        set1=set(nums)
        set_size=len(set1)

        if size==set_size:
            return False
        else:
            return True
        