class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        l=[0]
        c=0
        for i in gain:
            l.append(l[c]+i)
            c+=1
        return max(l)
