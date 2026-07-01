class Solution:

    def encode(self, strs: List[str]) -> str:
        return_str = ""
        for s in strs:
                return_str += f"{s}|"
        
        return return_str

    def decode(self, s: str) -> List[str]:
        return s.split("|")[:-1]
