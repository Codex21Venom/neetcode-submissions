class Solution:
    l=[]
    def encode(self, strs: List[str]) -> str:
        self.l=strs
        enc=" ".join(strs)
        return enc

    def decode(self, s: str) -> List[str]:
        return self.l

