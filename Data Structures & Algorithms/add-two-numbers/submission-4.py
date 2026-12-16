# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        head = ListNode()
        pre = None
        curr = None

        while l1 or l2:
            curr = head if not curr else ListNode()

            if l1 and l2:
                sum = l1.val + l2.val + carry
            elif l1:
                sum = l1.val + carry
            else:
                sum = l2.val + carry

            carry = 0
            if sum > 9:
                carry = sum // 10
                sum %= 10

            curr.val = sum
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
            if pre:
                pre.next = curr
            pre = curr

        if carry > 0:
            curr = ListNode(carry)
            pre.next = curr

        return head
