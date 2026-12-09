class Solution(object):
    def characterReplacement(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq=[0]*26
        l=0
        ans=0
        for i in range(len(s)):
            freq[ord(s[i])-65]+=1
            while(i-l+1)-max(freq)>k:
                freq[ord(s[l])-65]-=1
                l+=1
            ans=max(ans,i-l+1)
        return ans