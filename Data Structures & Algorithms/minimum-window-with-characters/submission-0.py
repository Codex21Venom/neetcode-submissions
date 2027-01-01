class Solution:
    def minWindow(self, s: str, t: str) -> str:
        td={}
        sd={}
        if t=="": return ""

        for i in t:
            td[i]=td.get(i,0)+1

        l=0
        res,reslen=[-1,-1],float("infinity")
        have, need=0, len(td)
        for r in range(len(s)):
            c=s[r]
            sd[c]=sd.get(c,0)+1

            if c in td and sd[c]==td[c]:
                have+=1

            while have==need:
                if (r-l+1) < reslen:
                    res=[l,r]
                    reslen=(r-l+1)
                sd[s[l]]-=1
                if s[l] in td and sd[s[l]]<td[s[l]]:
                    have-=1
                l+=1
        l,r=res
        if reslen!=float("infinity"):
            return s[l:r+1]
        else:
            return ""