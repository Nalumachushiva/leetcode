class Solution(object):
    def reverseBits(self, n):
        """
        :type n: int
        :rtype: int
        """
        n1=bin(n)[2:]
        n1=n1.zfill(32)
        n2=n1[::-1]
        return int(n2, 2)