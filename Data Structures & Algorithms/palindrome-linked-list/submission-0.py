# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        palindrome = ""

        while head.next != None:
            palindrome += str(head.val)
            head = head.next

        palindrome += str(head.val)
        print(palindrome)
        
        if palindrome == palindrome[::-1]:
            return True
        else:
            return False