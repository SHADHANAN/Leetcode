class Solution:
    def hammingWeight(self, n: int) -> int:
        bi=bin(n)[2:]
        tot=0
        for i in bi:
            tot+=int(i)
        return tot
        # print(sum(bi))