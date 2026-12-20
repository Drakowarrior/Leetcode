class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        def maxima(nums):  # the sum of max over all subarrays
            total, stack = 0, [-1]  # indices, their values go down
            for r, x in enumerate([*nums, inf]):
                while len(stack) > 1 and nums[stack[-1]] <= x:
                    i = stack.pop()
                    l = stack[-1]
                    total += nums[i] * (i - l) * (r - i)  # nums[i] is the max between l and r
                stack.append(r)
            return total

        return maxima(nums) + maxima([-x for x in nums])