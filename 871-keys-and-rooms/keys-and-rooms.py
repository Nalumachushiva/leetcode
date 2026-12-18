class Solution(object):
    def canVisitAllRooms(self, rooms):
        """
        :type rooms: List[List[int]]
        :rtype: bool
        """
        q=[]
        v=[]
        q.append(0)
        v.append(0)
        while q:
            data=q.pop(0)
            for i in rooms[data]:
                if i not in v:
                    v.append(i)
                    q.append(i)
            if len(v)==len(rooms):
                return True               
        return False