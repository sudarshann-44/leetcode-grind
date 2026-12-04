# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        if not head or not head.next:
            return

        # 1. find middle (slow ends at the end of the first half)
        slow, fast = head, head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        # 2. split and reverse the second half
        second = self.reverse_list(slow.next)
        slow.next = None
        first = head

        # 3. merge, saving next pointers before relinking
        while second:
            n1, n2 = first.next, second.next
            first.next = second
            second.next = n1
            first, second = n1, n2

    def reverse_list(self, head):
        prev = None
        while head:
            head.next, prev, head = prev, head, head.next
        return prev
        prev = None
        current_node = head
        while current_node:
            nxt = current_node.next
            current_node.next = prev
            prev = current_node
            current_node = nxt
        return prev 

    def print_list(self, head):
        temp_node = head
        path = ""
        while temp_node is not None:
            path = path + str(temp_node.val) + " - "
            temp_node = temp_node.next
        print(path)

# head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, None))))
head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
sol = Solution()
print(sol.print_list(head))
sol.reorderList(head)
print(sol.print_list(head))