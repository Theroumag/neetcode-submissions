class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen_num = {}

        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen_num:
                return [seen_num[complement], i]
            
            seen_num[num] = i
        
        