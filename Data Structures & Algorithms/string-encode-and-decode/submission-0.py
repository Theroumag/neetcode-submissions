class Solution:

    def encode(self, strs: List[str]) -> str:
        return_str = ""
        for i in range(len(strs)):
            if (i != len(strs)):
                return_str += f"{strs[i]}|"
            else:
                return_str += strs[i]
        
        return return_str

    def decode(self, s: str) -> List[str]:
        return s.split("|")[:-1]
