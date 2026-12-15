class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        l=[]
        for i in range(len(matrix)):
            l1=[]
            for j in range(len(matrix[0])-1,-1,-1):
                l1.append(matrix[j][i])
            l.append(l1)
        matrix[:]=l
        
        