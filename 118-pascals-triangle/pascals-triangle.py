class Solution(object):
    def generate(self, numRows):
        res=[0]*numRows
        for i in range(0,numRows):
            res[i]=[0]*(i+1)
            for j in range(i+1):
                if(j==0 or j==i):
                    res[i][j]=1
                else:
                    num=res[i-1][j-1]+res[i-1][j]
                    res[i][j]=num
        return res

        