class Solution(object):
    def checkInclusion(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        l=0
        r=len(s1)-1
        a=sorted(s1)
        while r<len(s2):
            if a==sorted(s2[l:r+1]):
                return True
            r+=1
            l+=1
        return False