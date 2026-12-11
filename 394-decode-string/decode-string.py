class Solution(object):
    def decodeString(self, s):
        """
        :type s: str
        :rtype: str
        """
        n=[]
        for i in s:
            if i !="]":
                n.append(i)
            else:
                res=""
                while n[-1]!="[":
                    a=n.pop()
                    res=a+res
                n.pop()
                num=""
                while n and n[-1].isdigit():
                    num=n.pop()+num
                n.append(int(num)*res)
        return "".join(n)