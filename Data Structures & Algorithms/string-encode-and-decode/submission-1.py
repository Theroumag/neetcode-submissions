class Solution:

    def encode(self, strs: List[str]) -> str:
        return_str = ""
        for i in range(len(strs)):
                return_str += f"{strs[i]}|"
        
        return return_str

    def decode(self, s: str) -> List[str]:
        return s.split("|")[:-1]
