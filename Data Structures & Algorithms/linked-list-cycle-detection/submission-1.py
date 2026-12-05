# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        slow=head
        fast=head

        iscycle=False

        if(fast==None):
            return iscycle


        while(fast.next):
            fast=fast.next.next
            slow=slow.next
            if(slow==fast):
                iscycle=True
                break
            if(fast==None):
                break
        return iscycle
        