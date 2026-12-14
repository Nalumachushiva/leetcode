class Solution(object):
    def validStrings(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        l=[]
        def generate(s):

            if len(s)==n:
                l.append(s)
                return
            if not s or s[-1]!="0":
                generate(s+"0")
            generate(s+"1")
        generate("")
        return l