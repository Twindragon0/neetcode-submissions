class Solution:
    def trap(self, height: List[int]) -> int:
        maxLeft = [0] * len(height)
        maxRight = [0] * len(height)
        
        for i, x in enumerate(height):
            if i == 0:
                maxLeft[i] = x
            else:
                maxLeft[i] = max(maxLeft[i-1], x)
        
        for i in range(len(height)-1, -1, -1):
            if i == len(height)-1:
                maxRight[i] = height[i]
            else:
                maxRight[i] = max(maxRight[i+1], height[i])
        
        ans = 0
        for i in range(1, len(height)-1):
            curr = height[i]
            if curr <= maxLeft[i-1] and curr <= maxRight[i+1]:
                ans += min(maxLeft[i-1], maxRight[i+1]) - curr
        return ans