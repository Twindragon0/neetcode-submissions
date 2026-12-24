class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        w, x1, x2 = len(nums1)-1, len(nums1)-1-len(nums2), len(nums2)-1
        while x1 >= 0 or x2 >= 0:
            if not x1 >= 0:
                nums1[w] = nums2[x2]
                x2 -= 1
            elif not x2 >= 0:
                nums1[w] = nums1[x1]
                x1 -= 1
            elif nums1[x1] >= nums2[x2]:
                nums1[w] = nums1[x1]
                x1 -= 1
            else:
                nums1[w] = nums2[x2]
                x2 -= 1
            w -= 1
        