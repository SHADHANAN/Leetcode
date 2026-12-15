class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        l=[]
        for i in range(len(matrix[0])):
            l1=[]
            for j in range(len(matrix)):
                l1.append(matrix[j][i])
            l.append(l1)
        return l