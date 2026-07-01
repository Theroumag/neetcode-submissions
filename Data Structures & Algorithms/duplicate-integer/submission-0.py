from collections import defaultdict

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        d = defaultdict(int)
        for n in nums:
            d[n] += 1
        
        for key, val in d.items():
            if (val > 1):
                return True
        
        return False