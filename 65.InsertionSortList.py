class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class ISS(object):
    def insertionSortList(self, head):
        t = ListNode(0)
        current = head

        while current:
            prev = t
            while prev.next and prev.next.val < current.val:
                prev = prev.next
            nxt = current.next
            current.next = prev.next
            prev.next = current

            current = nxt

        return t.next

if __name__ == '__main__':
    head = ListNode(1)
    head.next = ListNode(2)
    head.next.next = ListNode(9)
    head.next.next.next = ListNode(0)
    head.next.next.next.next = ListNode(4)
    obj = ISS()
    sorted_list = obj.insertionSortList(head)
    print(sorted_list)