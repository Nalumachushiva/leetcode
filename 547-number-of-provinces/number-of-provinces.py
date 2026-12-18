class Solution(object):
    def findCircleNum(self, isConnected):
        """
        :type isConnected: List[List[int]]
        :rtype: int
        """
        n=len(isConnected)
        v=set()
        count=0
        def dfs(start):
            v.add(start)
            for i in range(n):
                if isConnected[start][i]==1 and i not in v:
                    dfs(i)
        for i in range(n):
            if i not in v:
                count+=1
                dfs(i)
        return count
                