# Problem : https://leetcode.com/problems/partition-list/
# beats 100 %

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        dummy1 = ListNode(-101)
        dummy2 = ListNode(-101)
        prev1 = dummy1
        prev2 = dummy2
        current = head
        while current:
            nxt = current.next
            if current.val < x:
                current.next = None
                prev1.next = current
                prev1 = prev1.next
            else:
                current.next = None
                prev2.next = current
                prev2 = prev2.next
            current = nxt
        prev1.next =  dummy2.next
        return dummy1.next 

    