class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights)
        ans = -1
        while l <= r:
            mid = (l +r) // 2
            totalDays = 0
            curr = 0
            for weight in weights:
                if (curr + weight) > mid:
                    totalDays += 1
                    curr = 0
                curr += weight
            totalDays = (totalDays+1) if curr != 0 else totalDays
            if totalDays <= days:
                ans = mid
                r = mid - 1
            else:
                l = mid + 1
        return ans
