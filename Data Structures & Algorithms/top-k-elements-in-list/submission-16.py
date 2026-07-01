import heapq
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        freq_buckets = [[] for n in nums]
        result = []

        for n in nums:
            count[n] += 1

        for key, freq in count.items():
            freq_buckets[freq-1].append(key)

        for b in range(len(freq_buckets) - 1, -1, -1):
            for key in freq_buckets[b]:
                
                result.append(key)
        
            if len(result) == k:
                return result


