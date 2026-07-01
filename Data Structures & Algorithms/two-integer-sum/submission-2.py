import numpy as np

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d2_arr = []
        
        for i in range(len(nums)):
            d2_arr.append([ nums[i] + elem for elem in nums ])
 
        print(nums)

        for r_idx, row in enumerate(d2_arr):
            for c_idx, col in enumerate(row):
                if col == target:
                    print(f"{r_idx} + {c_idx} = {target}")
                    if r_idx != c_idx:
                        print('pass')
                        return [r_idx, c_idx]
        
        return []