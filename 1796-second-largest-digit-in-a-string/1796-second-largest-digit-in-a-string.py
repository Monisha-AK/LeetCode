class Solution:
    def secondHighest(self, s: str) -> int:
        l=[]
        for i in s:
            if i>='0' and i<='9':
                l.append(int(i))
        se=sorted(set(l))
        if len(se)==1 or len(se)==0:
            return -1
        return se[-2]
        