class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        con=set()
        i=0
        ans=0
        for r in range(len(s)):
            while s[r] in con:
                con.remove(s[i])
                i+=1
            con.add(s[r])
            ans=max(ans,len(con))
        return ans