class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        heap = []
        ans = []
        for i in range(k-1):
            heapq.heappush(heap, (-nums[i], i))
        for i in range(len(nums)-k+1):
            heapq.heappush(heap, (-nums[i+k-1], i+k-1))
            while heap[0][1] < i:
                heapq.heappop(heap)
            ans.append(-heap[0][0])
        return ans
            
        
