class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        ans = -1
        while l <= r:
            mid = (l + r) // 2
            total = sum([math.ceil(x / mid) for x in piles])
            if total > h:
                l = mid + 1
            else:
                ans = mid
                r = mid - 1 
        return ans