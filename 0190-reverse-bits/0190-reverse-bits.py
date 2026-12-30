class Solution:
    def reverseBits(self, n: int) -> int:
        a=bin(n)[2:].zfill(32)
        re=a[::-1]
        return int(re,2)