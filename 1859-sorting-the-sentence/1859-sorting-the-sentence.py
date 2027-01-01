class Solution:
    def sortSentence(self, s: str) -> str:
        l=list(s.split(" "))
        m=[""] * len(l)
        for i in l:
            n=int(i[-1])
            m[n-1]=i[:-1]
        sen=" ".join(m)
        return sen