class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freqs = [0] * 26
        l = r = 0
        ans = 0
        while r < len(s):
            freqs[ord(s[r]) - ord('A')] += 1
            while (r-l+1) - max(freqs) > k:
                freqs[ord(s[l]) - ord('A')] -= 1
                l += 1
            ans = max(ans, r-l+1)
            r += 1
        return ans