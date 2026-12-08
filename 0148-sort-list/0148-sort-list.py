# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        lst=[]

        temp=head
        while temp!=None:
            lst.append(temp.val)
            temp=temp.next
        lst.sort()
        
        temp=head
        i=0
        while temp!=None:
            temp.val=lst[i]
            temp=temp.next
            i+=1
        return head