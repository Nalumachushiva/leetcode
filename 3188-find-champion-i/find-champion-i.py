class Solution(object):
    def findChampion(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        n=len(grid)
        for i in range(n):
            c=0
            for j in range(n):
                if grid[i][j]==1:
                    c+=1
            if c==n-1:
                return i
        