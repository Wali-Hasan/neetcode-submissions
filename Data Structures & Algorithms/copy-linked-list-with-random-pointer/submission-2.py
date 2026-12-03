"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return head
        toCopy = {}
        dummy = head
        while dummy:
            toCopy[dummy] = Node(dummy.val)        
            dummy = dummy.next
        
        for node in toCopy:
            copy = toCopy[node]
            copy.next = toCopy[node.next] if node.next else None
            copy.random = toCopy[node.random] if node.random else None
        return toCopy[head]