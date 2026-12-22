class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) < len(nums2):
            return self.findMedianSortedArrays(nums2, nums1)
        l, r = -1, len(nums1)-1
        while l <= r:
            m1 = (l + r) // 2
            m2 = (len(nums1) + len(nums2)) // 2 - m1 - 2
            if m2 < -1:
                r = m1 - 1
                continue
            
            # if m2+1 is less than m1 then we need to shift m1 down so r = m1 - 1
            if (m1 >= 0 and m2+1 < len(nums2) and nums2[m2+1] < nums1[m1]):
                r = m1 - 1
            elif (m1+1 < len(nums1) and m2 >= 0 and nums1[m1+1] < nums2[m2]):
                l = m1 + 1
            else:
                if (len(nums1) + len(nums2)) % 2 == 0:
                    first = max(nums1[m1] if m1 != -1 else float("-inf"), nums2[m2] if m2 != -1 else float("-inf"))
                    second = min(nums1[m1+1] if m1+1 < len(nums1) else float("inf"), nums2[m2+1] if m2+1 < len(nums2) else float("inf"))
                    return (first+second) / 2
                else:
                    return min(nums1[m1+1] if m1+1 < len(nums1) else float("inf"), nums2[m2+1] if m2+1 < len(nums2) else float("inf"))
            