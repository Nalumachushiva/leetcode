class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        s={}
        a=[]
        for i in nums2:
            while a and a[-1]<i:
                b=a.pop()
                s[b]=i
            a.append(i)
        print(s)
        ans=[]
        for i in nums1:
            if i in s:
                ans.append(s[i])
            else:
                ans.append(-1)
        return ans