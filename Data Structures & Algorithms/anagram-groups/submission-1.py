from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anag = defaultdict(list)
        

        for s in strs:
            ordered = "".join(sorted(s))
            anag[ordered].append(s)
        
        return list(anag.values())



                
        