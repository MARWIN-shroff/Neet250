#1929. Concatenation of Array
# Description
# You are given an integer array nums of length n. Create an array ans of length 2n where ans[i] == nums[i] and ans[i + n] == nums[i] for 0 <= i < n (0-indexed).

# Specifically, ans is the concatenation of two nums arrays.

# Return the array ans.

# Approach1:It initializes an empty result list, repeats the outer loop twice, and appends every element of nums during each iteration. The original list is not modified.
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = []
        for i in range(2):
            for num in nums:
                ans.append(num)
        return ans

# Approach2: This code creates a new array that contains the original nums array repeated twice (nums + nums).It initializes a result array of size 2n and fills both the current index and the corresponding index in the second half with the same value in a single loop.
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * (2 * n)
        for i, num in enumerate(nums):
            ans[i] = ans[i + n] = num
        return ans  


