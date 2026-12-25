class Solution:
    def reverse(self, x: int) -> int:
        if x < 0:
            sign = -1
            x = -x
        else:
            sign = 1

        reversed_num = 0

        while x > 0:
            digit = x % 10
            reversed_num = reversed_num * 10 + digit
            x = x // 10

        reversed_num = reversed_num * sign

        if reversed_num < -2147483648 or reversed_num > 2147483647:
            return 0
        else:
            return reversed_num
