# Intuition: In a valid star graph, the center node appears in every single edge, so it is the only common node between any two edges.
# Approach: Check if the first node of the first edge appears in the second edge; if it does, it is the center, otherwise the second node of the first edge is the center.
# Time Complexity: O(1)
# Space Complexity: O(1)

class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        return edges[0][0] if edges[0][0] in edges[1] else edges[0][1]