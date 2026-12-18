class Solution(object):
    def destCity(self, paths):
        """
        :type paths: List[List[str]]
        :rtype: str
        """
        s=[]
        for  u,v in paths:
            s.append(u)
        for u,v in paths:
            if v not in s:
                return v