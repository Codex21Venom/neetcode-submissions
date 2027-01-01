class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        j=0
        for i in range(m,m+n):
            nums1[i]=nums2[j]
            j+=1
        def merge_sort(ar):
            if len(ar)<=1:
                return ar
            mid=len(ar)//2
            left=ar[:mid]
            right=ar[mid:]
            merge_sort(left)
            merge_sort(right)

            i,j,k=0,0,0
            while i<len(left) and j<len(right):
                if left[i]<=right[j]:
                    ar[k]=left[i]
                    i+=1
                else:
                    ar[k]=right[j]
                    j+=1
                k+=1
            while i<len(left):
                ar[k]=left[i]
                k+=1
                i+=1
            while j<len(right):
                ar[k]=right[j]
                k+=1
                j+=1
            return ar

        merge_sort(nums1)

        