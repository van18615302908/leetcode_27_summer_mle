# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def reverseKGroup(self, head, k):
        """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]
        """
        def revers_k(start,tail):
            to_move = start
            next_tail = tail.next
            while 1:
                next_move = to_move.next
                to_move.next = next_tail

                if next_tail == tail:
                    return tail,start
                
                next_tail = to_move
                to_move = next_move

        
        dummy = ListNode(0)
        count = 0
        start = head
        before =dummy
        while head:
            count += 1
            next_head = head.next
            if count % k == 0:
                tail = head
                new_head, new_tail = revers_k(start,tail)
                before.next = new_head
                start = new_tail.next
                head = new_tail.next
                before = new_tail
            head = next_head
        return dummy.next


if __name__ == "__main__":
    s = Solution()
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(3)
    head.next.next.next = ListNode(4)
    head.next.next.next.next = ListNode(5)
    res = s.reverseKGroup(head, 2)
    while res:
        print(res.val)
        res = res.next
        