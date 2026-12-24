# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #the process of reversing a singly linked list. I am traversing through the list normally. initialize a temp pointe
        prev, curr = None, head

        while curr is not None:
            
            nextNode = curr.next

            curr.next = prev

            prev = curr 

            curr = nextNode
        
        return prev


