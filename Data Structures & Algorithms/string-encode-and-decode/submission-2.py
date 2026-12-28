class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        if len(strs)==0:
            return "bloate12"
        for i in range(len(strs)-1):
            s = s + strs[i] + "_;_"
        s = s + strs[-1]
        return s

    def decode(self, s: str) -> List[str]:
        if s == "bloate12":
            return []
        l = s.split("_;_")
        return l
