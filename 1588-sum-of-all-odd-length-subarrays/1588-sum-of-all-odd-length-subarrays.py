class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        l=[]
        for i in range(len(arr)):
            for j in range(i,len(arr)):
                a=arr[i:j+1]
                if(len(a)%2!=0):
                    l.append(sum(a))
        return sum(l)
           