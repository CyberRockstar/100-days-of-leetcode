class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        index = 1

        for i in range(1, len(nums)):
            if nums[i] != nums[index - 1]:
                nums[index] = nums[i]
                index += 1
            else:
                continue

        return index
