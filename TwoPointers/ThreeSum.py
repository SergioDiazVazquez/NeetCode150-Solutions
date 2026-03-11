from typing import List
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        i = 0
        res = []
        while i < len(nums):
            j = i + 1
            while j < len(nums):
                k = j + 1
                while k < len(nums):
                    if nums[i] + nums[j] + nums[k] == 0:
                        triplet = sorted([nums[i], nums[j], nums[k]])
                        if triplet not in res:
                            res.append(triplet)
                    k += 1
                j += 1
            i += 1
        return res
nums = [-1,0,1,2,-1,-4]
print(Solution().threeSum(nums))
                    
