class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        l=[]
        for i in arr:
            cou=arr.count(i)
            if(cou<2):
                l.append(i)
        if(k>len(l)):
            return ""
        else:
            return l[k-1]
