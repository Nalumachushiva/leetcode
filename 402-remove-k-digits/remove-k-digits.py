class Solution(object):
    def removeKdigits(self, num, k):
        """
        :type num: str
        :type k: int
        :rtype: str
        """
        s=[]
        for i in num:
            while s and k>0 and s[-1]>i:
                s.pop()
                k-=1
            s.append(i)
        if k>0:
            s=s[:-k]
        return "".join(s).lstrip("0") or "0"
