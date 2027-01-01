# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, head1: ListNode | None, head2: ListNode | None) -> ListNode | None:
        head0 = ListNode(0)
        current = head0
        carry = 0

        while head1 or head2 or carry:
            a = head1.val if head1 else 0
            b = head2.val if head2 else 0 

            total = a + b + carry 
            carry = total//10

            current.next = ListNode(total % 10)
            current = current.next 

            if head1:
                head1 = head1.next 
            if head2:
                head2 = head2.next 
        return head0.next

