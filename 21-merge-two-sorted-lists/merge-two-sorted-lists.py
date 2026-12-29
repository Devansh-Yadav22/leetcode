# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        newlist=ListNode()
        cur=newlist
        cur1=list1
        cur2=list2
        while((cur1 is not None) and (cur2 is not None)):
            if (cur1.val<cur2.val):
                cur.next = ListNode(cur1.val)
                cur1=cur1.next
            else:
                cur.next = ListNode(cur2.val)
                cur2=cur2.next
            cur=cur.next
        if(cur1 is not None):
            cur.next=cur1
        elif(cur2 is not None):
            cur.next=cur2
        return newlist.next
