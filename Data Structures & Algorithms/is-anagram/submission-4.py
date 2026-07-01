from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict_s = defaultdict(int)
        dict_t = defaultdict(int)

        for let in s:
            dict_s[let] += 1

        for let in t:
            dict_t[let] += 1

        return dict_s == dict_t