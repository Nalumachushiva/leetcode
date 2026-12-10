class Solution(object):
    def findAnagrams(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: List[int]
        """
        if len(s) < len(p):
            return []
            
        freq_p = {}

        for j in p:
            freq_p[j] = freq_p.get(j,0) + 1

        # count = []
        # for i in range(len(s)-len(p)+1):
        #     freq_s = {}
        #     for j in range(i,i+len(p)):
        #         freq_s[s[j]] = freq_s.get(s[j],0) + 1
        #     if freq_s == freq_p:
        #         count.append(i)
        
        # return count

        count = []
        freq_s = {}
        for i in range(len(p)):
            freq_s[s[i]] = freq_s.get(s[i],0) + 1

        if freq_s == freq_p:
            count.append(0)

        for i in range(len(p),len(s)):
            freq_s[s[i]] = freq_s.get(s[i],0) + 1
            freq_s[s[i-len(p)]] -= 1
            if freq_s[s[i-len(p)]] == 0:
                freq_s.pop(s[i-len(p)])
            if freq_s == freq_p:
                count.append(i - len(p) + 1)

        return count