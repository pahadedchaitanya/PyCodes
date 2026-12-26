from queue import PriorityQueue

class ListNode:
    def __init__(self, v=0, n=None):
        self.val = v
        self.next = n

class MergKList:
    def mergeKLists(self, lists):
        head = ListNode(0)
        cur = head
        pq = PriorityQueue()

        for x in range(len(lists)):
            if lists[x]:
                pq.put((lists[x].val, x, lists[x]))

        while not pq.empty():
            _, x, node = pq.get()
            if node.next:
                pq.put((node.next.val, x, node.next))
            cur.next = node
            cur = node

        return head.next


def buildList(arr):
    head = ListNode(arr[0])
    cur = head

    for i in range(1, len(arr)):
        cur.next = ListNode(arr[i])
        cur = cur.next

    return head

mkl = MergKList()
inp = [[1,4,5],[1,3,4],[2,6]]
lists = []
for i in inp:
    lists.append(buildList(i))
op = mkl.mergeKLists(lists)
while op:
    print(op.val, end=" ")
    op = op.next