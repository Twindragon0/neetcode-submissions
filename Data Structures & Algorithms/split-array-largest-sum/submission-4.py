class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        l, r = max(nums), sum(nums)
        ans = -1
        while l <= r:
            mid = (l + r) // 2
            currK = 0
            curr = 0
            for num in nums:
                curr += num
                if curr > mid:
                    curr = num
                    currK += 1
            currK += 1
            if currK <= k:
                ans = mid
                r = mid - 1
            else:
                l = mid + 1
        return ans
                