class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        ls=[]
        l,l1=0,0
        for i in range(len(nums1)+len(nums2)-1):
            if l<=len(nums1)-1 and l1<=len(nums2)-1 and nums1[l]<nums2[l1]:
                ls.append(nums1[l])
                l+=1
            elif l<=len(nums1)-1 and l1<=len(nums2)-1 and nums1[l]==nums2[l1]:
                ls.append(nums1[l])
                l+=1
                l1+=1
            elif l<=len(nums1)-1 and l1<=len(nums2)-1 and nums1[l]>nums2[l1]:
                ls.append(nums2[l1])
                l1+=1
            else:
                break
        while l<=len(nums1)-1:
            ls.append(nums1[l])
            l+=1
        while l1<=len(nums2)-1:
            ls.append(nums2[l1])
            l1+=1
        fl,fr=0,len(ls)-1
        mid=fl+(fr-fl)//2
        if len(ls)%2==0:
            return (ls[mid]+ls[mid+1])/2
        else:
            return ls[mid] 