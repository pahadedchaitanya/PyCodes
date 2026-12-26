class SetIntersect(object):
    def intersection(self, nums1, nums2):
        nums1 = set(nums1)
        nums2 = set(nums2)
        if len(nums1) > len(nums2):
            temp = nums2
            num = nums1
        else:
            temp = nums1
            num = nums2
        ans = []
        for i in temp:
            if i in num and i not in ans:
                ans.append(i)
        return ans
s = SetIntersect()
arr1 = list(map(int, input("Enter first array: ").split()))
arr2 = list(map(int, input("Enter second array: ").split()))
ans = s.intersection(arr1,arr2)
print(*ans)
                
            

        
