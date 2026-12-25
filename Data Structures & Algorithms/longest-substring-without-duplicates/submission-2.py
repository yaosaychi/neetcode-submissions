class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        # tmmzuxt
        left = 0
        longest = 0
        for i in range(len(s)):
            if s[i] in window:                
                while s[i] in window:
                    window.remove(s[left])
                    left += 1

            window.add(s[i])
            longest = max(longest, len(window))

        return longest
