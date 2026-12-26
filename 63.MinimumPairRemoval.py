import heapq
class Solution(object):
    def minimumPairRemoval(nums):
        n = len(nums)
        heap = []
        for i in range(n - 1):
            heapq.heappush(heap, (nums[i] + nums[i + 1], i))
        removed = [False] * n
        op = 0
        while True:
            prev = -1
            flag = True
            for i in range(n):
                if removed[i]:
                    continue
                if prev > nums[i]:
                    flag = False
                    break
                prev = nums[i]

            if flag:
                return op
            found = False
            while heap:
                s, i = heapq.heappop(heap)
                if i < n - 1 and not removed[i] and not removed[i + 1]:
                    found = True
                    break
            if not found:
                return op
            nums[i] = nums[i] + nums[i + 1]
            removed[i + 1] = True
            if i < n - 1:
                heapq.heappush(heap, (nums[i] + nums[i + 1], i))
            op += 1
        return op

output = Solution.minimumPairRemoval(list(map(int, input("Enter the Numbers: ").rstrip().split())))
print(output)