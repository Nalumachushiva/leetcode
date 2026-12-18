class Solution(object):
    def validPath(self, n, edges, source, destination):
        """
        :type n: int
        :type edges: List[List[int]]
        :type source: int
        :type destination: int
        :rtype: bool
        """
        graph=[]
        for i in range(n):
            graph.append([])
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
        q=[]
        v=set()
        q.append(source)
        v.add(source)
        while q:
            data=q.pop(0)
            if data==destination:
                return True
            for i in graph[data]:
                if i not in v:
                    v.add(i)
                    q.append(i)
        return False
