class Solution(object):
    def validPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        l=0
        r=len(s)-1
        while l<r:
            if s[l]!=s[r]:
                a=s[l+1:r+1]
                b=s[l:r]
                if a==a[::-1] or b==b[::-1]:
                    return True
                else:
                    return False
            l+=1
            r-=1
        return True