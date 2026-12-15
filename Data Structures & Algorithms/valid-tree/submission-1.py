from collections import defaultdict

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        visited = [False]*n
        adj = defaultdict(list)
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        def dfs(u, parent):
            visited[u] = True

            for v in adj[u]:
                if v == parent:
                    continue
                if visited[v]:
                    return True
                if dfs(v,u):
                    return True
            
            return False


        if dfs(0, -1):
            return False
        
        for i in range(n):
            if visited[i] == False:
                return False
            
        
        return True
