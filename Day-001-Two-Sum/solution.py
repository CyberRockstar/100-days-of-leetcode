class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        # Store numbers and their positions as we go
        num_positions = {}

        for index, number in enumerate(nums):

            # Find number needed to reach the target
            needed_number = target - number

            # Check whether we have already seen that number
            if needed_number in num_positions:
                return [num_positions[needed_number], index]

            # Remember the current number and its index
            num_positions[number] = index
