import heapq
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        freq_buckets = [[] for n in nums]
        result = []

        for n in nums:
            count[n] += 1

        print(count)
        

        for key, freq in count.items():
            print(f"freq_buckets[{freq-1}].append({key})")
            freq_buckets[freq-1].append(key)

        print(freq_buckets)

        for b in range(len(freq_buckets) - 1, -1, -1):
            print(f"picking from bucket {b}")
            for key in freq_buckets[b]:
                
                result.append(key)
            
            print(result)
            if len(result) == k:
                return result


