class Solution:
    def customSortString(self, order: str, s: str) -> str:
        f={}
        for i in s:
            f[i]=f.get(i,0)+1
        a=[]
        for i in order:
            if i in s:
                a.append(i*f[i])
                del f[i]
        for i,v in f.items():
            a.append(i*v)
        return "".join(a)