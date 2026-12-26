class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self, head=None):
        self.head = head

    def insert(self, v):
        n = ListNode(v)
        if not self.head:
            self.head = n
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = n

    def get(self, pos):
        cur = self.head
        i = 0
        while cur:
            if i == pos:
                return cur.val
            cur = cur.next
            i += 1
        raise IndexError("Index out of range")

    def length(self):
        cur = self.head
        cnt = 0

        while cur:
            cnt += 1
            cur = cur.next
        return cnt


class Solution(object):
    def sortList(self, head):
        if not head:
            return None

        arr = []

        cur = head
        while cur:
            arr.append(cur.val)
            cur = cur.next

        arr.sort()

        new_head = ListNode(arr[0])  # this is LeetCode's ListNode
        cur = new_head

        for i in range(1, len(arr)):
            cur.next = ListNode(arr[i])
            cur = cur.next

        return new_head



head = ListNode(726)
head.next = ListNode(102)
head.next.next = ListNode(652)
head.next.next.next = ListNode(189)
obj = Solution()
anslist = obj.sortList(head)
print(anslist)