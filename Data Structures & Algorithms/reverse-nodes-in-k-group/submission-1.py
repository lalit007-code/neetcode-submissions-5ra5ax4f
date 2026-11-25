# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # maintain previous header and tail next
        # using dummy node
        dummy = ListNode(0,head)
        groupPrev = dummy

        while True:
            kth = self.findKth(groupPrev,k)
            # print(kth)
            if not kth:
                break
            
            groupNext = kth.next
            prev,curr = kth.next, groupPrev.next
            while curr != groupNext:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
            
            # connecting to dummy or connecting to prev Group
            tmp = groupPrev.next
            # print(tmp.val)
            groupPrev.next = kth
            groupPrev = tmp
            # print(groupPrev.val)
        return dummy.next
    
    def findKth(self,curr,k):
        while curr and k > 0:
            curr = curr.next
            k -= 1
        return curr
