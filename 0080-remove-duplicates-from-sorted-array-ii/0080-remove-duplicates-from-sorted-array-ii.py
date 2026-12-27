class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        n = len(nums)
        left = 2

        for right in range(2, len(nums)):
            if nums[right] != nums[left-2]:
                nums[left] = nums[right]
                left += 1
        return min(left, len(nums))
        