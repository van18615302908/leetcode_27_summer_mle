# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def swapPairs(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        
        def swap_2(node1,node2):
            temp = node1.val
            node1.val = node2.val
            node2.val = temp
        
        res = head
        while head.next:
            swap_2(head, head.next)
            head = head.next.next
        return res
