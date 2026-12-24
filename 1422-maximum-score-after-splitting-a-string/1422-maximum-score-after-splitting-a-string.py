class Solution:
    def maxScore(self, s: str) -> int:
        i=0
        j=i+1
        l=""
        r=""
        ma=0
        for k in range(len(s)-1):
            l=s[:j]
            r=s[j:]
            a=l.count('0')
            b=r.count('1')
            i+=1
            j+=1
            c=a+b
            if(c>ma):
                ma=c
        return ma