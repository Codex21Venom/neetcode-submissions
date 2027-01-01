class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        ch=strs[0]
        for i in range(len(ch)):
            for s in strs:
                if i==len(s) or ch[i]!=s[i]:
                    return ch[:i]
        return ch
