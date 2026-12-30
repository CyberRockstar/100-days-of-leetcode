class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        index = 0

        # Move all non-zero numbers forward
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[index] = nums[i]
                index += 1

        # Fill remaining positions with zeros
        while index < len(nums):
            nums[index] = 0
            index += 1
