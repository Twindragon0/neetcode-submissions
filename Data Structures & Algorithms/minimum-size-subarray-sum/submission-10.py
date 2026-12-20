class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        ans = float("inf")
        l = r = 0
        currSum = 0
        while r < len(nums):
            while currSum >= target:
                ans = min(ans, r-l)
                currSum -= nums[l]
                l += 1
            currSum += nums[r]
            r += 1
        while currSum >= target:
            ans = min(ans, r-l)
            currSum -= nums[l]
            l += 1
        return ans if ans != float("inf") else 0