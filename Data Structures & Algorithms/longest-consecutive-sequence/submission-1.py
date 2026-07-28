class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if nums == []:
            return 0
        srt = set(nums)
        starts = []

        for num in srt:
            if num-1 not in srt:
                starts.append(num)

        best_len = 1
        best_start = nums[0]
        curr_len = 1

        for start in starts:
            depth = 1
            while start+depth in srt:
                curr_len += 1
                depth += 1

            if best_len < curr_len:
                best_len = curr_len
                best_start = start

            curr_len = 1
            print(best_len, best_start)

        return best_len