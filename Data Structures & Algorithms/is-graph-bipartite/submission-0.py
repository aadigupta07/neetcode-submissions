class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        # maybe union find, and then check size. Potentially want to make sure no odd sizes edge wise
        seen = set()

        n = len(graph)
        if n == 1:
            return False

        parent = [0] * n
        for i in range(n):
            parent[i] = i

        size = [1] * n


        def find(x):
            if x != parent[x]:
                parent[x] = find(parent[x])
            return parent[x]
        
        def union(a, b):
            rootA = find(a)
            rootB = find(b)

            if rootA == rootB:
                return False
            
            if size[rootA] < size[rootB]:
                rootA, rootB = rootB, rootA
            
            parent[rootB] = rootA
            size[rootA] += size[rootB]
            return True
        
        for u in range(len(graph)):
            for nei in graph[u]:
                if not union(u, nei):
                    if size[find(u)] % 2 == 1 and (min(u, nei), max(u, nei)) not in seen:
                        return False
                seen.add((min(u, nei), max(u, nei)))
        
        return True
        
            
        # only doesn't work if there is a cycle in the component and the length is odd, everything else works









