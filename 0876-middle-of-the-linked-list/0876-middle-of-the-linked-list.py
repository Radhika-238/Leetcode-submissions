# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        if not head:
            return 
        if not head.next:
            return head 
        
        length = 0
        current = head 

        while current:
            current = current.next
            length += 1
        length = ((length)//2) 
        while length:
            head = head.next 
            length -= 1
        return head