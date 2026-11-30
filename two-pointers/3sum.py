"""
3Sum · Medium · Two pointers
Patterns: Two pointers, Sorting & custom comparators
Solved in the Lab on 2026-11-30 · 30 min · accepted 133/133
"""

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums = sorted(nums)
        n = len(nums)
        triplets = []
        for i in range(n - 2):
            if nums[i] > 0:
                break 
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            l, r = i + 1, n - 1
            while l < r:
                total = nums[i] + nums[l] + nums[r]
                if total < 0:
                    l += 1
                elif total > 0:
                    r -= 1
                else:
                    triplets.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
        return triplets
