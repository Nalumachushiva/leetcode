class Solution(object):
    def frequencySort(self, s):
        """
        :type s: str
        :rtype: str
        """
        freq={}
        for i in s:
            freq[i]=freq.get(i,0)+1
        res=[]
        for k, v in sorted(freq.items(),key=lambda item:item[1],reverse=True):
            res.append(k*v)
        return "".join(res)