# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def mergeKLists(self, lists):
        """
        :type lists: List[Optional[ListNode]]
        :rtype: Optional[ListNode]
        """
        def merge_2(A,B):
            C = ListNode(0)
            D = C
            while A or B:
                if not A:
                    D.next = B
                    break
                if not B:
                    D.next = A
                    break
                if A.val < B.val:    
                    D.next = A
                    D = D.next
                    A = A.next
              
                else:
                    D.next = B
                    D = D.next
                    B = B.next
                
            return C.next

        if not lists:
            return None
        if len(lists) == 1:
            return lists[0]
        mid = len(lists) // 2
        left = self.mergeKLists(lists[:mid])
        right = self.mergeKLists(lists[mid:])
        
        return merge_2(left, right)

