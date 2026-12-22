class Solution:
    def majorityElement(self, nums: list[int]) -> int:

        # Create a dictionary to store number frequencies
        count = {}

        # Count how many times each number appears
        for num in nums:
            count[num] = count.get(num, 0) + 1

            # Check if the number appears more than half the array size
            if count[num] > len(nums) // 2:
                return num
