class Solution:
    def encode(self, strs: List[str]) -> str:
        l=[]
        enc="".join(strs)
        for i in strs:
            count=len(i)
            l.append(count)
        self.l=l
        return enc

    def decode(self, s: str) -> List[str]:
        check=[]
        for i in range(len(self.l)):
            check.append(s[:self.l[i]])
            s=s[self.l[i]:]
        return check