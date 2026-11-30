# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    count = 0
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, next=head)
        def helper(cur):
            if not cur:
                return 
            
            
            latest = helper(cur.next)
            self.count += 1
            if self.count == n + 1:
                cur.next = cur.next.next

        helper(dummy)
        return dummy.next