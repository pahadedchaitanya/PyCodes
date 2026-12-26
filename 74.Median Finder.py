class MedianFinder(object):

    def __init__(self):
        self.arr = []

    def addNum(self, num):
        i = 0
        while i < len(self.arr) and self.arr[i] < num:
            i += 1
        self.arr.insert(i, num)

    def findMedian(self):
        n = len(self.arr)

        if n % 2 == 1:
            return float(self.arr[n // 2])
        else:
            return (self.arr[n // 2 - 1] + self.arr[n // 2]) / 2.0

def main():
    obj = MedianFinder()

    obj.addNum(1)
    obj.addNum(2)

    print(obj.findMedian())

    obj.addNum(3)

    print(obj.findMedian())


if __name__ == "__main__":
    main()


'''
import heapq

class MedianFinder(object):

    def __init__(self):
        self.l = [] 
        self.r = []  

    def addNum(self, num):
        heapq.heappush(self.l, -num)

        heapq.heappush(self.r, -heapq.heappop(self.l))

        if len(self.l) < len(self.r):
            heapq.heappush(self.l, -heapq.heappop(self.r))

    def findMedian(self):
        if len(self.l) > len(self.r):
            return float(-self.l[0])
        return (-self.l[0] + self.r[0]) / 2.0
'''