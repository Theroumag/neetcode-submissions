from math import prod

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans = []
        for i in range(len(nums)):
            ans.append(prod(nums[:i]) * prod(nums[i+1:]))

        return ans