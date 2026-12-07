"""
Sliding Window Maximum · Hard · Sliding window
Patterns: Sliding window, Queues & deque
Solved in the Lab on 2026-12-07 · 22 min · accepted 166/166
"""

from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        if not nums or k <= 0:
            return []
        if k > n:
            return [max(nums)]
        dq = deque()  # Stores indices; values are in strictly decreasing order
        res = []
        for i, num in enumerate(nums):
            # 1. Remove indices from the front that are outside the current window
            if dq and dq[0] <= i - k:
                dq.popleft()
            # 2. Maintain decreasing order: remove smaller elements from the back
            while dq and nums[dq[-1]] <= num:
                dq.pop()
            # 3. Add current index
            dq.append(i)
            # 4. Record the maximum once the first full window of size k is reached
            if i >= k - 1:
                res.append(nums[dq[0]])
        return res
