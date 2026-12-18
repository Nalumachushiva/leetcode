class Solution(object):
    def findSmallestSetOfVertices(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: List[int]
        """
        indeg=[0]*n
        for u,v in edges:
            indeg[v]+=1
        ans=[]
        for i in range(n):
            if indeg[i]==0:
                ans.append(i)
        return ans