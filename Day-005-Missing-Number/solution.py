class Solution:
    def missingNumber(self, nums: list[int]) -> int:

        n = len(nums)

        # Check every number from 0 to n
        for number in range(n + 1):

            found = False

            # Search for the number in the given list
            for value in nums:

                if value == number:
                    found = True
                    break

            # If the number is not found, it is missing
            if found == False:
                return number
            else:
                continue
