class Solution(object):
    def findAllRecipes(self, recipes, ingredients, supplies):
        """
        :type recipes: List[str]
        :type ingredients: List[List[str]]
        :type supplies: List[str]
        :rtype: List[str]
        """
        graph={}
        d={}
        for i in recipes:
            graph[i]=[]
            d[i]=0

        for i in range(len(recipes)):
            d[recipes[i]]=len(ingredients[i])
            for j in ingredients[i]:
                if j not in graph:
                    graph[j]=[]
                graph[j].append(recipes[i])
        q=[]
        ans=[]
        for i in supplies:
            q.append(i)
        while q:
            data=q.pop(0)
            if data in d:
                ans.append(data)
            if data in graph:
                for i in graph[data]:
                    d[i]-=1
                    if d[i]==0:
                        q.append(i)
        return ans   