# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def mergeTwoLists(self, list1, list2):
        """
        :type list1: Optional[ListNode]
        :type list2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        head = ListNode()
        
        val_before = -int(1e9)
        if list1 and list2:
            if list1.val < list2.val:
                head.val = list1.val
                list1 = list1.next
            else:
                head.val = list2.val
                list2 = list2.next
        elif list1:
            head.val = list1.val
            list1 = list1.next
        elif list2:
            head.val = list2.val
            list2 = list2.next
        else:
            return None
        res = head
        while list1 and list2:
            if list1.val < list2.val:
                head.next = ListNode(list1.val)
                head = head.next
                list1 = list1.next
            else:
                head.next = ListNode(list2.val)
                head = head.next
                list2 = list2.next
        if list1:
            head.next = list1
        if list2:
            head.next = list2
        return res