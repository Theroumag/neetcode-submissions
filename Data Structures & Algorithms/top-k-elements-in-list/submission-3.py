from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        countedFrq = defaultdict(int)

        for i in nums:
            countedFrq[i] += 1
        print(countedFrq)
        
        sorted_items = sorted(countedFrq.items(), key=lambda tup: tup[1], reverse=True)
        print(sorted_items)

        output = []
        for i in range(k):
            print(sorted_items[i], end="\t")
            print(sorted_items[i][0])
            output.append(sorted_items[i][0])

        return output
