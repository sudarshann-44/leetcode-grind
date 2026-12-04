# Problem : https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list/
# solved on my own yeahh

# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteMiddle(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """

        # solving this by using the 2 pointer so when fast reaches to end the slow lands on the middle node
        # then we remove the link
        #  

        if head is None or head.next is None:
            return None
        
        fast = head
        slow = head
        prev = None
        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        if not slow.next:
            head.next = None
        else:
            prev.next = prev.next.next

        return head