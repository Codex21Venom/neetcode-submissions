class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict={}
        for s in strs:
            sort_st="".join(sorted(s))
            if sort_st in dict:
                dict[sort_st].append(s)
            else:
                dict[sort_st]=[s]
        return list(dict.values())
