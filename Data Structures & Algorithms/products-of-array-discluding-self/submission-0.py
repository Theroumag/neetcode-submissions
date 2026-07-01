from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans = []
        for i in range(len(nums)):
            before = nums[:i]
            after = nums[i+1:]

            product_before = self.product(before)
            product_after = self.product(after)

            ans.append(product_before * product_after)

        return ans
    
    def product(self, lst):
        if len(lst) == 0:
            return 1
        
        total = 1
        for i in lst:
            total *= i
        return total