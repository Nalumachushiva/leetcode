class Solution(object):
    def countGoodSubstrings(self, s):
        """
        :type s: str
        :rtype: int
        """
        k=3
        l=0
        c=0
        n=len(s)
        freq={}
        if n<3:
            return 0
        for i in range(k):
            freq[s[i]]=freq.get(s[i],0)+1
        if len(freq)==k:
            c+=1
        for i in range(k,n):
            left=s[i-k]
            freq[left]-=1
            if freq[left]==0:
                del freq[left]
            freq[s[i]]=freq.get(s[i],0)+1
            if len(freq)==3:
                c+=1
        return c
