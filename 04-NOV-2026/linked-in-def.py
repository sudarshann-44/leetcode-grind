# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def traverse_list(head: ListNode):
        current_node = head
        while current_node:
            print(current_node.val)
            current_node = current_node.next


head = ListNode(1, ListNode(2, ListNode(3, ListNode(4))))

# traverse_list(head)


class Solution:
    def swapPairs(self, head):
         current_node = head
         while current_node.next:
            next_node = current_node.next
            current_node.val, next_node.val = next_node.val, current_node.val
            if next_node.next:
                current_node = next_node.next
            else:
                 break
         return head
    
sol = Solution()
traverse_list(sol.swapPairs(None))