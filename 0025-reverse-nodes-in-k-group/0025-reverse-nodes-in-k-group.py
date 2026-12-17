# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        dummy = ListNode(0,head)
        groupPrev = dummy 
        while True : 
            kth = groupPrev
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next
            groupNext = kth.next
            prev, cur = groupNext, groupPrev.next
            while cur != groupNext :
                nxt = cur.next
                cur.next = prev
                prev, cur = cur, nxt
            first = groupPrev.next
            groupPrev.next = kth
            groupPrev = first 
        