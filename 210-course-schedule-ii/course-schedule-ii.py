class Solution(object):
    def findOrder(self, numCourses, prerequisites):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: List[int]
        """
        graph={}
        for i in range(numCourses):
            graph[i]=[]
        for u,v in prerequisites:
            graph[v].append(u)
        d={}
        for u in graph:
            d[u]=0
        for u in graph:
            for v in graph[u]:
                d[v]+=1
        q=[]
        ans=[]
        for i in graph:
            if d[i]==0:
                q.append(i)
        while q:
            data=q.pop(0)
            ans.append(data)
            for i in graph[data]:
                d[i]-=1
                if d[i]==0:
                    q.append(i)
        return ans if len(ans) == numCourses else []