"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
        clone = {}

        queue = deque()
        queue.append(node)
        clone[node] = Node(node.val, [])

        while queue:
            curr = queue.popleft()

            for nei in curr.neighbors:
                if nei not in clone:
                    clone[nei] = Node(nei.val, [])
                    queue.append(nei)
                clone[curr].neighbors.append(clone[nei])

                
        
        return clone[node]



